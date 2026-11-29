"""Tests for scripts/privacy_lint.py.

All personal data here is fake. Test strings are assembled at runtime so this file
itself does not trip the linter when it scans the repository.
"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import privacy_lint as pl  # noqa: E402  # pyright: ignore[reportMissingImports]

PHONE = "+41 (0)78 " + "123 45 67"
EMAIL = "jane.doe" + "@mailbox.test"
PROFILE = f"""# Personal Profile

- **Full Name**: Jane Doe
- **Birth Date**: 0{3}.0{4}.19{85}
- **Address**: Teststrasse 9, 3000 Bern
- **Phone**: {PHONE}
- **Email**: {EMAIL}
- **LinkedIn**: linkedin.com/in/{"janedoe"}
- **GitHub**: github.com/janedoe
- **Current Salary**: 93,700 {"CHF"}
- **Target Salary**: 101-117k {"CHF"}
"""


def scan(text, profile: str | None = PROFILE, allow=()):
    rules = pl.build_rules(profile, allow)
    return [f.rule for f in pl.scan_text("file.md", text, rules)]


class ProfileRules(unittest.TestCase):
    def test_phone_in_any_spelling(self):
        for text in ("078 123 45 67", "+41~78~123~45~67", "0781234567"):  # privacy-lint: allow (fake test data)
            self.assertIn("profile:phone", scan(text), text)

    def test_email_address_handle_birthdate(self):
        self.assertIn("profile:email", scan(f"contact {EMAIL.upper()}"))
        self.assertIn("profile:address", scan(r"\address{Teststrasse 9}{3000 Bern}"))
        self.assertIn("profile:linkedin", scan("linkedin.com/in/" + "janedoe"))
        self.assertIn("profile:birthdate", scan("Born: 03.04." + "1985"))
        self.assertIn("profile:birthdate", scan("1985" + "-04-03"))

    def test_salary_figures(self):
        for text in ("was 93'700 " + "CHF", "93,700", "goal 117k", "range 101k"):
            self.assertIn("profile:salary", scan(text), text)

    def test_public_identity_is_not_flagged(self):
        self.assertEqual(scan("Jane Doe, github.com/janedoe"), [])

    def test_without_profile_only_generic_rules_run(self):
        self.assertEqual(scan("Teststrasse 9", profile=None), [])


class GenericRules(unittest.TestCase):
    def test_swiss_phone(self):
        self.assertIn("generic:phone", scan("call 044 " + "296 80 01", profile=None))

    def test_placeholder_phone_passes(self):
        self.assertEqual(scan("+41 79 000 00 00", profile=None), [])

    def test_email(self):
        self.assertIn("generic:email", scan("x " + "someone@corp.ch", profile=None))  # privacy-lint: allow (fake test data)
        self.assertEqual(scan("firstname.lastname@example.com", profile=None), [])

    def test_birthdate_needs_context(self):
        self.assertIn("generic:birthdate", scan("geboren am 12.05." + "1979", profile=None))
        self.assertEqual(scan("Zeugnis vom 12.05.2019", profile=None), [])

    def test_home_path(self):
        self.assertIn("generic:home-path", scan("/Users/" + "alice/dev/x", profile=None))
        self.assertEqual(scan("/Users/you/project", profile=None), [])

    def test_chf_amount(self):
        self.assertIn("generic:salary", scan("CHF " + "135'000", profile=None))
        self.assertIn("generic:salary", scan("125" + "k CHF", profile=None))

    def test_allowlist_and_inline_marker(self):
        hit = "x " + "someone@corp.ch"  # privacy-lint: allow (fake test data)
        self.assertEqual(scan(hit, profile=None, allow=[r"someone@corp\.ch"]), [])
        self.assertEqual(scan(hit + "  <!-- privacy-lint: allow -->", profile=None), [])


class Output(unittest.TestCase):
    def test_findings_are_masked(self):
        rules = pl.build_rules(PROFILE, ())
        (finding,) = pl.scan_text("f.md", "mail " + EMAIL, rules)
        self.assertNotIn(EMAIL, str(finding))
        self.assertIn("f.md:1", str(finding))


if __name__ == "__main__":
    unittest.main()
