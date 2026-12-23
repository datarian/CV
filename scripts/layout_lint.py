#!/usr/bin/env python3
"""Keep files where they belong.

Rules:
- unknown-entry: only the entries listed in ALLOWED may exist in those folders.
- not-ignored: private files and folders are gitignored, whatever the file type.
- application / compiled-name: resume folders and PDFs follow the naming pattern,
  without LaTeX leftovers or portrait copies.
- dead-path: repository paths named in tracked files exist.

Private files only exist locally, so CI effectively checks the tracked files.
A new top-level or docs/ entry is a deliberate decision: add it to ALLOWED.

Usage: layout_lint.py
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {
    ".": {
        ".agents", ".claude", ".claude-plugin", ".cursor-plugin", ".githooks", ".github",
        ".gitignore", ".privacy-allowlist", ".superpowers", ".worktrees", "AGENTS.md",
        "CLAUDE.md", "GEMINI-EXTENSION.md", "GEMINI.md", "LICENSE", "README.md", "assets",
        "docs", "gemini-extension.json", "package.json", "resources", "resumes", "scripts",
        "skills", "tests",
    },
    "docs": {
        "JOB_AGENT_RESEARCH.md", "MISSING_INFORMATION.example.md", "MISSING_INFORMATION.md",
        "PERSONAL_PROFILE.example.md", "PERSONAL_PROFILE.md", "knowledge", "sources",
        "style-guide", "superpowers",
    },
    "resumes": {"compiled", "customized", "templates"},
    "resumes/templates": {"CV_template.tex"},
}
PRIVATE = [
    ".claude/", "docs/JOB_AGENT_RESEARCH.md", "docs/MISSING_INFORMATION.md",
    "docs/PERSONAL_PROFILE.md", "docs/sources/", "docs/superpowers/", "resources/",
    "resumes/compiled/", "resumes/customized/",
]
SYSTEM_FILES = {".git", ".DS_Store"}
APPLICATION_ID = re.compile(r"\d{4}_\d{2}_\d{2}_[a-z0-9_]+")
COMPILED_PDF = re.compile(r"\d{4}(_\d{2}){4}_\w+_(CV|cover_letter)_[a-z]{2}\.pdf")
LATEX_LEFTOVERS = {".aux", ".log", ".out", ".fls", ".fdb_latexmk", ".gz", ".toc", ".bbl", ".blg"}
PORTRAIT_COPY = re.compile(r"portrait.*\.(jpe?g|png)$", re.I)
# A path from the repository root that ends in a file extension or a slash.
REPO_PATH = re.compile(
    r"(?<![\w./$}-])(?:assets|docs|resources|resumes|scripts|skills|tests)/[\w./-]*(?:\.[a-z]+|/)")


def _entries(folder):
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.name not in SYSTEM_FILES)


def _git(root, *args):
    # Ignore the user's global excludes: they would hide gaps in this repo's .gitignore.
    return subprocess.run(["git", "-c", "core.excludesFile=/dev/null", *args],
                          cwd=root, capture_output=True, text=True)


def _is_ignored(root, path):
    return _git(root, "check-ignore", "-q", "--no-index", path).returncode == 0


def check_entries(root):
    for folder, allowed in ALLOWED.items():
        for entry in _entries(root / folder):
            if entry.name not in allowed:
                yield (f"{entry.relative_to(root)}: [unknown-entry] move it to its home "
                       "(see AGENTS.md) or add it to ALLOWED in scripts/layout_lint.py")


def check_private(root):
    for path in PRIVATE:
        probe = path + "probe.md" if path.endswith("/") else path
        if not _is_ignored(root, probe):
            yield f"{path}: [not-ignored] private location is not fully covered by .gitignore"


def check_resumes(root):
    for app in _entries(root / "resumes/customized"):
        name = app.relative_to(root)
        if not (app.is_dir() and APPLICATION_ID.fullmatch(app.name)):
            yield f"{name}: [application] expected a folder named YYYY_MM_DD_company_role"
            continue
        for file in _entries(app):
            if file.suffix in LATEX_LEFTOVERS:
                yield f"{name}/{file.name}: [application] LaTeX leftover, delete it"
            elif PORTRAIT_COPY.search(file.name):
                yield f"{name}/{file.name}: [application] portrait copy, point \\photo at resources/"
    for pdf in _entries(root / "resumes/compiled"):
        if not COMPILED_PDF.fullmatch(pdf.name):
            yield (f"{pdf.relative_to(root)}: [compiled-name] expected "
                   "YYYY_MM_DD_HH_MM_company_role_CV_en.pdf (or _cover_letter_)")


def check_paths(root):
    for name in _git(root, "ls-files", "-z").stdout.split("\0"):
        file = root / name
        if not name or name.startswith("tests/") or file.is_symlink() or not file.is_file():
            continue
        # Skills may name paths relative to their own folder.
        bases = [root, file.parent, root.joinpath(*Path(name).parts[:2])]
        for lineno, line in enumerate(file.read_text("utf-8", "replace").splitlines(), 1):
            for path in REPO_PATH.findall(line):
                if not any((b / path).exists() for b in bases) and not _is_ignored(root, path):
                    yield f"{name}:{lineno}: [dead-path] {path} does not exist"


def check(root):
    return [finding for rule in (check_entries, check_private, check_resumes, check_paths)
            for finding in rule(root)]


def main():
    findings = check(ROOT)
    for finding in findings:
        print(finding, file=sys.stderr)
    if findings:
        print(f"\nlayout-lint: {len(findings)} problem(s).", file=sys.stderr)
        return 1
    print("layout-lint: clean.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
