#!/usr/bin/env python3
"""Block personal data from entering tracked files.

Two rule sets:
- profile rules, built at runtime from the gitignored docs/PERSONAL_PROFILE.md
  (address, phone, email, LinkedIn handle, birth date, salary figures). Name and
  GitHub handle are public authorship and are not checked.
- generic rules that need no private data (Swiss phone numbers, email addresses,
  birth dates next to "born/geb.", home-directory paths, CHF amounts), so CI can
  run them without the profile.

Usage:
  privacy_lint.py            scan all tracked files (CI, manual)
  privacy_lint.py --staged   scan staged content (pre-commit hook)

Exceptions: regexes in .privacy-allowlist (one per line), or "privacy-lint: allow"
on the same line. Matches are printed masked so they never land in logs.
"""
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "docs" / "PERSONAL_PROFILE.md"
ALLOWLIST = ROOT / ".privacy-allowlist"
INLINE_ALLOW = "privacy-lint: allow"
SEP = r"[\s~().'/-]*"  # separators people and LaTeX put between digits
MONTHS = [
    ("january", "januar"), ("february", "februar"), ("march", "märz"), ("april", "april"),
    ("may", "mai"), ("june", "juni"), ("july", "juli"), ("august", "august"),
    ("september", "september"), ("october", "oktober"), ("november", "november"),
    ("december", "dezember"),
]

GENERIC = {
    "generic:phone": r"(?<![\d.])(?:\+41|0041|0)" + SEP + r"(?:\(0\)" + SEP + r")?[1-9]\d"
                     + SEP + r"\d{3}" + SEP + r"\d{2}" + SEP + r"\d{2}(?!\d)",
    "generic:email": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "generic:birthdate": r"(?i)(?:born|geb(?:oren|\.)|birth|geburts|birthdaycake)[^\n]{0,30}?"
                         r"\b\d{1,2}\.\s?\d{1,2}\.\s?(?:19|20)\d\d\b",
    "generic:home-path": r"/(?:Users|home)/(?!you\b|username\b|user\b|\$)[A-Za-z][\w.-]*/",
    "generic:salary": r"(?i)(?:CHF|Fr\.)\s?\d{2,3}['’,]\d{3}\b|\b\d{2,3}['’,]\d{3}\s?(?:CHF|Fr\.)"
                      r"|\b\d{2,3}\s?k\s?CHF\b",
}
# Generic hits that are placeholders or public by construction.
GENERIC_EXEMPT = re.compile(
    r"000\D{0,3}00\D{0,3}00$|@(?:example\.(?:com|org|net)|[\w.-]*\.test)$"
    r"|noreply@anthropic\.com$|@users\.noreply\.github\.com$",
    re.I,
)


@dataclass
class Finding:
    path: str
    line: int
    rule: str
    match: str

    def __str__(self):
        shown = self.match[:2] + "*" * max(len(self.match) - 2, 3)
        return f"{self.path}:{self.line}: [{self.rule}] {shown}"


def _fields(profile):
    """Yield (key, value) from '- **Key**: value' lines of the profile."""
    for m in re.finditer(r"^\s*-?\s*\*\*([^*]+)\*\*:\s*(.+)$", profile, re.M):
        yield m.group(1).strip().lower(), m.group(2).strip()


def _digits_pattern(digits):
    return SEP.join(digits)


def _profile_rules(profile):
    rules = {}

    def add(rule, pattern):
        rules.setdefault(rule, []).append(pattern)

    for key, value in _fields(profile):
        if key in ("phone", "mobile", "telefon"):
            digits = re.sub(r"\D", "", value)
            digits = re.sub(r"^(?:0041|41)?0?", "", digits)  # national significant number
            if len(digits) >= 8:
                add("profile:phone", _digits_pattern(digits))
        elif key in ("email", "e-mail"):
            add("profile:email", "(?i)" + re.escape(value))
        elif key in ("address", "adresse"):
            street = value.split(",")[0].strip()
            add("profile:address", "(?i)" + r"\s+".join(map(re.escape, street.split())))
        elif key == "linkedin":
            handle = value.rstrip("/").rsplit("/", 1)[-1]
            add("profile:linkedin", r"(?i)linkedin\.com/in/" + re.escape(handle) + r"\b")
        elif "birth" in key or "geburts" in key:
            m = re.search(r"(\d{1,2})\.(\d{1,2})\.(\d{4})", value)
            if m:
                d, mo, y = (int(x) for x in m.groups())
                names = "|".join(MONTHS[mo - 1])
                add("profile:birthdate",
                    rf"(?i)\b0?{d}\.\s?0?{mo}\.\s?{y}\b|\b{y}-{mo:02d}-{d:02d}\b"
                    rf"|\b{d}\.?\s(?:{names})\s{y}\b|\b(?:{names})\s{d},?\s{y}\b")
        elif "salary" in key or "gehalt" in key or "lohn" in key:
            for k in _salary_thousands(value):
                add("profile:salary", rf"(?<![\d.,'’]){k}(?:\s?k\b|['’, ]?\d{{3}}(?![\d.,]))")
    return rules


def _salary_thousands(value):
    """Thousands figures in a salary line: '98,500' -> 98, '101-117k' -> 101, 117."""
    found = set()
    for m in re.finditer(r"\b(\d{2,3})['’,]?(\d{3})\b", value):
        found.add(int(m.group(1)))
    for m in re.finditer(r"\b(\d{2,3})\s*[-–]\s*(\d{2,3})\s*k\b", value, re.I):
        found.update(int(x) for x in m.groups())
    for m in re.finditer(r"\b(\d{2,3})\s*k\b", value, re.I):
        found.add(int(m.group(1)))
    return sorted(found)


def build_rules(profile_text, allow_patterns):
    """Compile rules. profile_text=None runs the generic rules only."""
    rules = {name: [pat] for name, pat in GENERIC.items()}
    if profile_text:
        rules.update(_profile_rules(profile_text))
    compiled = {name: [re.compile(p) for p in pats] for name, pats in rules.items()}
    allow = [re.compile(p) for p in allow_patterns]
    return compiled, allow


def scan_text(path, text, rules):
    compiled, allow = rules
    findings = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if INLINE_ALLOW in line:
            continue
        for name, patterns in compiled.items():
            for pat in patterns:
                for m in pat.finditer(line):
                    hit = m.group(0)
                    if name.startswith("generic:") and GENERIC_EXEMPT.search(hit):
                        continue
                    if any(a.search(hit) for a in allow):
                        continue
                    findings.append(Finding(path, lineno, name, hit))
    return findings


def _git(*args):
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, check=True).stdout


def _files(staged):
    if staged:
        names = _git("diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z")
    else:
        names = _git("ls-files", "-z")
    for name in filter(None, names.decode().split("\0")):
        path = ROOT / name
        if path.is_symlink() or not path.is_file():  # symlinks point at files scanned anyway
            continue
        blob = _git("show", f":{name}") if staged else path.read_bytes()
        if b"\0" not in blob[:8000]:  # skip binaries
            yield name, blob.decode("utf-8", errors="replace")


def main(argv):
    staged = "--staged" in argv
    profile = PROFILE.read_text(encoding="utf-8") if PROFILE.exists() else None
    allow = []
    if ALLOWLIST.exists():
        allow = [ln.strip() for ln in ALLOWLIST.read_text().splitlines()
                 if ln.strip() and not ln.startswith("#")]
    rules = build_rules(profile, allow)
    findings = [f for name, text in _files(staged) for f in scan_text(name, text, rules)]
    for f in findings:
        print(f, file=sys.stderr)
    if findings:
        print(f"\nprivacy-lint: {len(findings)} possible personal-data match(es). Remove them, "
              f"or allow public ones via .privacy-allowlist / '{INLINE_ALLOW}'.", file=sys.stderr)
        return 1
    mode = "staged files" if staged else "tracked files"
    rule_set = "profile + generic rules" if profile else "generic rules (no profile found)"
    print(f"privacy-lint: {mode} clean ({rule_set}).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
