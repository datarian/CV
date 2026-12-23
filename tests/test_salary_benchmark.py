"""Tests for skills/resume-market-analysis/scripts/salary_benchmark.py (no network)."""
import contextlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "skills" / "resume-market-analysis" / "scripts"))
import salary_benchmark as sb  # noqa: E402  # pyright: ignore[reportMissingImports]


def args(**changes):
    values = dict(canton="ZH", industry=62, occupation=25, position=5, education=1, age=40, gender="female")
    values.update(changes)
    return sb.parse_args([part for key, value in values.items() for part in (f"--{key}", str(value))])


def area(name, *quartiles):
    return {"label": {"labelE": name}, **dict(zip(("p25", "p50", "p75"), quartiles))}


class Payloads(unittest.TestCase):
    def test_same_profile_for_both_calculators(self):
        salarium, seco = sb.salarium_payload(args(canton="BS")), sb.seco_payload(args(canton="BS"))
        self.assertEqual((salarium["regionCode"], seco["kanton"]), (3, "kan_12"))
        self.assertEqual((salarium["nogaId"], seco["brancheId"]), (62, "23"))
        self.assertEqual((salarium["managementLevelCode"], seco["stellungImBetrieb"]), (3, "ber_5"))
        self.assertEqual((salarium["workYearCode"], seco["dienstjahre"]), (0, "0"))
        self.assertEqual(salarium["genderCode"], 1)

    def test_every_canton_has_one_salarium_region(self):
        cantons = " ".join(sb.SALARIUM_REGIONS.values()).split()
        self.assertEqual(sorted(cantons), sorted(sb.CANTONS))

    def test_industry_seco_does_not_cover(self):
        with self.assertRaises(sb.NoData):
            sb.seco_payload(args(industry=84))

    def test_missing_value_is_an_error(self):
        with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
            sb.parse_args(["--canton", "ZH"])


class Results(unittest.TestCase):
    def test_salarium_hides_unreliable_figures(self):
        result = {"statisticalResults": [{"value": v} for v in (10, 20, 30)], "quality": 2}
        with self.assertRaises(sb.NoData):
            sb.salarium_range(result, 4)
        self.assertEqual(sb.salarium_range({**result, "quality": 4}, 4), ("region ZH", [10, 20, 30]))

    def test_seco_falls_back_to_the_next_larger_area(self):
        result = {"ergebnisKanton": area("AI", -1, -1, -1), "ergebnisseArbeitsmarktregionen": [],
                  "ergebnisseGrossregionen": [area("East", 10, 20, 30)], "ergebnisSchweiz": area("CH", 1, 2, 3)}
        self.assertEqual(sb.seco_range(result), ("East", [10, 20, 30]))
        nothing = area("x", -1, -1, -1)
        with self.assertRaises(sb.NoData):
            sb.seco_range({**result, "ergebnisseGrossregionen": [], "ergebnisSchweiz": nothing})

    def test_report_keeps_one_source_when_the_other_fails(self):
        def broken(_):
            raise OSError("timed out")
        text, found = sb.report(args(), [("A", "https://a.example", broken),
                                         ("B", "https://b.example", lambda _: ("ZH", [1000, 2000, 3000]))])
        self.assertTrue(found)
        self.assertIn("use https://a.example", text)
        self.assertIn("| B | ZH | 12,000 | 24,000 | 36,000 |", text)
        self.assertFalse(sb.report(args(), [("A", "https://a.example", broken)])[1])


if __name__ == "__main__":
    unittest.main()
