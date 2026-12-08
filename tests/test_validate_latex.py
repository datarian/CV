"""Tests for skills/resume-render-pdf/scripts/validate_latex.py."""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "resume-render-pdf" / "scripts"))
import validate_latex as vl  # noqa: E402  # pyright: ignore[reportMissingImports]

PREAMBLE = r"""\documentclass[10pt,a4paper,sans]{moderncv}
\moderncvstyle{fancy}
% moderncv sets every \cvitem/\cventry text in a p-column
\renewcommand*{\cventry}[7][.5ex]{%
  \savebox{\cventryyearbox}{\hintstyle{#2}}%
  \setlength{\cventrytitleboxwidth}{\widthof{\usebox{\cventryyearbox}}}}
"""


def errors(body: str, preamble: str = PREAMBLE):
    issues = []
    content = preamble + "\\begin{document}\n" + body + "\n\\end{document}\n"
    vl.validate_document_class(content, issues)
    vl.validate_cventry_args(content, issues)
    return [i for i in issues if i.severity == "error"]


class CventryArgs(unittest.TestCase):
    def test_preamble_redefinition_and_helper_macros_are_ignored(self):
        self.assertEqual(errors(r"\cventry{2020}{Title}{Co}{City}{}{Text}"), [])

    def test_wrong_argument_count_in_body_is_reported_with_its_line(self):
        found = errors("\n" + r"\cventry{2020}{Title}{Co}{City}{Text}")
        self.assertEqual(len(found), 1)
        self.assertIn("found 5", found[0].message)
        self.assertEqual(found[0].line_num, PREAMBLE.count("\n") + 3)

    def test_commented_out_entry_is_ignored(self):
        self.assertEqual(errors(r"% \cventry{2020}{Title}"), [])

    def test_escaped_percent_does_not_start_a_comment(self):
        self.assertEqual(errors(r"\cventry{2020}{Title}{Co}{City}{}{99.9\,\% Verfügbarkeit}"), [])


class Placeholders(unittest.TestCase):
    def test_placeholder_in_comment_is_ignored_but_in_body_reported(self):
        issues = []
        vl.validate_placeholders("% Replace all [PLACEHOLDER] values\n[PLACEHOLDER]\n", issues)
        self.assertEqual([i.line_num for i in issues], [2])


class TemplateInstructions(unittest.TestCase):
    def test_leftover_instructions_give_one_warning_at_the_first_line(self):
        issues = []
        content = "\\section{Profil}\n% CUSTOMIZATION: Tailor this\n% Source: docs/PERSONAL_PROFILE.md - Languages\n"
        vl.validate_template_instructions(content, issues)
        self.assertEqual([(i.severity, i.line_num) for i in issues], [("warning", 2)])
        self.assertIn("2 template instruction", issues[0].message)

    def test_section_dividers_and_layout_comments_are_fine(self):
        issues = []
        vl.validate_template_instructions(PREAMBLE + "% ====\n% PROFIL\n% ====\n", issues)
        self.assertEqual(issues, [])


class DocumentClass(unittest.TestCase):
    def test_non_moderncv_class_is_an_error(self):
        found = errors("", preamble=PREAMBLE.replace("{moderncv}", "{article}"))
        self.assertTrue(any("Document class" in i.message for i in found))


class Template(unittest.TestCase):
    def test_project_template_has_no_errors(self):
        content = (ROOT / "resumes" / "templates" / "CV_template.tex").read_text()
        issues = []
        vl.validate_document_class(content, issues)
        vl.validate_cventry_args(content, issues)
        vl.validate_template_instructions(content, issues)
        self.assertEqual([str(i) for i in issues], [])


if __name__ == "__main__":
    unittest.main()
