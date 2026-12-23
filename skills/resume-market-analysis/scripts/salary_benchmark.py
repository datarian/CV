#!/usr/bin/env python3
"""Query the two federal salary calculators and print both yearly ranges.

- Salarium (Federal Statistical Office): survey 2024, by major region
- National wage calculator (SECO): survey 2022, by canton

Both sites have no documented API; this uses the requests their own pages send. If one
changes or is down, its row says so and links to the form. Figures the sites themselves
withhold (too few companies or employees) are reported as "no reliable data".

How to choose the values: see "Salary Benchmarking" in ../SKILL.md.

Usage:
    salary_benchmark.py --find-occupation "data scientist"
    salary_benchmark.py --canton ZH --industry 62 --occupation 25 --position 5 \\
        --education 1 --age 40 --gender female
"""
import argparse
import json
import sys
import urllib.request

SALARIUM = "https://www.salarium.bfs.admin.ch"
SECO = "https://nlr.seco.admin.ch"
SECO_FORM = SECO + "/lohnberechnung"

CANTONS = ("ZH BE LU UR SZ OW NW GL ZG FR SO BS BL SH AR AI SG GR AG TG TI VD VS NE GE JU").split()
SALARIUM_REGIONS = {1: "VD VS GE", 2: "BE FR SO NE JU", 3: "BS BL AG", 4: "ZH",
                    5: "GL SH AR AI SG GR TG", 6: "LU UR SZ OW NW ZG", 7: "TI"}
# SECO groups the two-digit NOGA divisions; the position in this list is its industry id.
SECO_INDUSTRIES = [
    (10, 11), (13, 14, 15), (16, 17, 18), (19, 20), (21,), (22, 23), (24, 25), (26,), (27,),
    (28,), (29, 30), (31, 32, 33), (35,), (36, 37, 38, 39), (41, 42, 43), (45, 46), (47,),
    (49, 50, 51, 52), (53,), (55, 56), (58, 59, 60), (61,), (62, 63), (64, 66), (65,), (68,),
    (69, 70, 71), (72,), (73, 74, 75), (77, 79, 80, 81, 82), (78,), (85,), (86, 87, 88),
    (90, 91, 92, 93), (94, 95), (96,)]


class NoData(Exception):
    """The calculator has no reliable figure for this profile."""


def _request(url, payload=None):
    data = json.dumps(payload).encode() if payload else None
    request = urllib.request.Request(url, data, {"Content-Type": "application/json"})
    with urllib.request.urlopen(request, timeout=20) as response:
        body = response.read()
    if not body:
        raise NoData("this occupation or position is not available in this industry")
    return json.loads(body)


def salarium_payload(a):
    region = next(code for code, cantons in SALARIUM_REGIONS.items() if a.canton in cantons.split())
    return {
        "regionCode": region, "nogaId": a.industry, "occupationalGroupCode": a.occupation,
        "managementLevelCode": {1: 1, 2: 1, 3: 2, 4: 2, 5: 3}[a.position],
        "educationLevelCode": a.education, "ageCode": a.age, "workYearCode": a.years,
        "workHourValue": a.hours, "companySizeCode": 1 if a.employees < 20 else 2 if a.employees < 50 else 3,
        "genderCode": {"male": 0, "female": 1}[a.gender], "permitCode": 1,  # 1 = Swiss
        "hasBonusCode": int(a.bonus), "hasThirteenSalaryCode": 1, "hasHourContractCode": 0,
    }


def seco_payload(a):
    industry = next((i for i, group in enumerate(SECO_INDUSTRIES, 1) if a.industry in group), None)
    if industry is None:
        raise NoData("industry not covered")
    return {
        "kanton": f"kan_{CANTONS.index(a.canton) + 1}", "brancheId": str(industry),
        "berufsgruppe": f"isc_{a.occupation}", "stellungImBetrieb": f"ber_{a.position}",
        "ausbildung": f"aus_{a.education}", "alter": str(a.age), "dienstjahre": str(a.years),
        "wochenstunden": str(a.hours),
    }


def salarium_range(result, region):
    """Return (area, monthly quartiles). The website hides quality 1 and 2, and so do we."""
    if result["quality"] < 3 or not result["statisticalResults"]:
        raise NoData("too few companies or employees in this industry and region")
    caution = " (interpret with caution)" if result["quality"] == 3 else ""
    return f"region {SALARIUM_REGIONS[region]}{caution}", [r["value"] for r in result["statisticalResults"]]


def seco_range(result):
    """Return (area, monthly quartiles) for the smallest area with data; -1 means none."""
    areas = [result["ergebnisKanton"], *result["ergebnisseArbeitsmarktregionen"],
             *result["ergebnisseGrossregionen"], result["ergebnisSchweiz"]]
    for area in areas:
        if area and area["p50"] > 0:
            return area["label"]["labelE"], [area["p25"], area["p50"], area["p75"]]
    raise NoData("too few companies or observations")


def salarium(a):
    payload = salarium_payload(a)
    result = _request(SALARIUM + "/api/Calculation/calculate-salary", payload)
    return salarium_range(result, payload["regionCode"])


def seco(a):
    return seco_range(_request(SECO + "/api/calculations/lohnresult", seco_payload(a)))


def report(a, sources):
    """Return (markdown, whether any source delivered figures)."""
    lines = ["| Calculator | Area | P25 | Median | P75 |", "|---|---|---|---|---|"]
    found = False
    for name, form, query in sources:
        try:
            area, monthly = query(a)
            low, median, high = (f"{round(value * 12, -3):,}" for value in monthly)
            lines.append(f"| {name} | {area} | {low} | {median} | {high} |")
            found = True
        except NoData as reason:
            lines.append(f"| {name} | no reliable data: {reason} | - | - | - |")
        except Exception as error:  # an undocumented API can fail in any way; keep the other source
            lines.append(f"| {name} | request failed ({error}); use {form} | - | - | - |")
    values = ", ".join(f"{key} {value}" for key, value in vars(a).items() if key != "find_occupation")
    lines += ["", "CHF gross per year, incl. 13th salary, private sector only.", f"Values used: {values}"]
    return "\n".join(lines), found


def find_occupation(title):
    matches = set()
    for language in ("en", "de"):
        for job in _request(f"{SALARIUM}/api/Data/professions/{language}"):
            for name in (job["valueMale"], job["valueFemale"]):
                if title.lower() in (name or "").lower():
                    matches.add((job["occupationalGroupCode"], name))
    return sorted(matches)


def parse_args(argv):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--find-occupation", metavar="TITLE", help="list occupation groups for a job title")
    parser.add_argument("--canton", type=str.upper, choices=CANTONS, metavar="ZH", help="canton of the workplace")
    parser.add_argument("--industry", type=int, help="employer's main activity, two-digit NOGA division")
    parser.add_argument("--occupation", type=int, help="two-digit occupation group (CH-ISCO-19)")
    parser.add_argument("--position", type=int, choices=range(1, 6),
                        help="1 senior, 2 middle, 3 lower management, 4 supervises work, 5 no management")
    parser.add_argument("--education", type=int, choices=range(1, 9),
                        help="1 university/ETH, 2 university of applied sciences, 3 higher vocational, "
                             "4 teacher training, 5 baccalaureate, 6 apprenticeship, 7 in-company, 8 none")
    parser.add_argument("--age", type=int)
    parser.add_argument("--gender", choices=("male", "female"), help="used by Salarium only")
    parser.add_argument("--hours", type=int, default=42, help="full-time hours per week (default: 42)")
    parser.add_argument("--years", type=int, default=0, help="years with this employer (default: 0, new hire)")
    parser.add_argument("--employees", type=int, default=50, help="company size (default: 50 or more)")
    parser.add_argument("--bonus", action="store_true", help="the job pays a bonus (Salarium only)")
    args = parser.parse_args(argv)
    required = ("canton", "industry", "occupation", "position", "education", "age", "gender")
    missing = [f"--{name}" for name in required if getattr(args, name) is None]
    if missing and not args.find_occupation:
        parser.error("missing " + ", ".join(missing))
    return args


def main(argv):
    args = parse_args(argv)
    if args.find_occupation:
        matches = find_occupation(args.find_occupation)
        print("\n".join(f"{group}  {name}" for group, name in matches) or "No match; try a broader title.")
        return 0 if matches else 1
    text, found = report(args, [("Salarium (2024)", SALARIUM, salarium), ("SECO (2022)", SECO_FORM, seco)])
    print(text)
    return 0 if found else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
