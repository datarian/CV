"""Tests for scripts/layout_lint.py."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import layout_lint as ll  # noqa: E402  # pyright: ignore[reportMissingImports]

APP = "resumes/customized/2025_11_10_company_role"


class LayoutRules(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        subprocess.run(["git", "init", "-q", self.root], check=True)
        self.write(".gitignore", "\n".join(ll.PRIVATE))

    def write(self, path, text=""):
        file = self.root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text)

    def rules(self):
        subprocess.run(["git", "add", "-A"], cwd=self.root, check=True)
        return [f.split("[")[1].split("]")[0] for f in ll.check(self.root)]

    def test_clean_layout_passes(self):
        self.write(f"{APP}/posting.md")
        self.write(f"{APP}/2025_11_10_company_role.tex")
        self.write("resumes/compiled/2025_11_10_14_30_company_role_CV_en.pdf")
        self.write("resumes/compiled/2025_11_10_14_30_company_role_cover_letter_de.pdf")
        self.write("resources/portrait.jpg")
        self.write(".DS_Store")
        self.assertEqual(self.rules(), [])

    def test_unknown_entries(self):
        for path in ("listings/a.pdf", "docs/job_postings/a.md", "resumes/templates/me.jpg"):
            with self.subTest(path):
                self.write(path)
                self.assertIn("unknown-entry", self.rules())
                (self.root / path).unlink()
                (self.root / path).parent.rmdir()

    def test_private_folder_must_be_ignored_for_every_file_type(self):
        ignored = "\n".join(p for p in ll.PRIVATE if p != "resources/")
        self.write(".gitignore", ignored + "\nresources/*.jpg")
        self.assertEqual(self.rules(), ["not-ignored"])

    def test_application_folder(self):
        for path in ("resumes/customized/loose.md", "resumes/customized/company_role/a.md",
                     f"{APP}/cv.aux", f"{APP}/CV_Portrait_casual.jpg"):
            with self.subTest(path):
                self.write(path)
                self.assertEqual(self.rules(), ["application"])
                (self.root / path).unlink()
                if not path.startswith((APP, "resumes/customized/loose")):
                    (self.root / path).parent.rmdir()

    def test_compiled_name(self):
        self.write("resumes/compiled/2025_11_10_1430_company_role_CV_en.pdf")
        self.assertEqual(self.rules(), ["compiled-name"])

    def test_dead_path(self):
        self.write("README.md", "Run `scripts/gone.py`.")
        self.assertEqual(self.rules(), ["dead-path"])

    def test_paths_that_are_fine(self):
        self.write("skills/demo/assets/template.md")
        self.write("skills/demo/SKILL.md", "Copy assets/template.md to resumes/customized/{id}/.\n"
                   "Skills/experiences, https://example.com/docs/x.html, docs/PERSONAL_PROFILE.md")
        self.assertEqual(self.rules(), [])


if __name__ == "__main__":
    unittest.main()
