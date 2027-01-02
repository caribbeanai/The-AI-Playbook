"""Check the CAIA December 2026 teaching extract. Author: Adrian Dunkley.

Run with Python 3.9+ and the standard library. No network access required.
Method: https://caribbeanaiassociation.com/ai-opportunity-index/methodology/
Risk metadata: https://caribbeanaiassociation.com/ai-risk-index/map/scores.json
"""
import csv
import math
from collections import Counter
from pathlib import Path
from statistics import median

DATA = Path(__file__).with_name("caia-december-2026.csv")
# Each tuple gives adoption, revenue lift and cost reduction as fractions.
ASSUMPTIONS = {
    "low": (0.10, 0.015, 0.015),
    "base": (0.25, 0.035, 0.03),
    "high": (0.40, 0.06, 0.05),
}
TOTALS = {"low": 453491320, "base": 2426522705, "high": 6555562471}
STATUS = {"current": 16, "carried-forward": 14, "estimate": 5}


def load_rows(path=DATA):
    with Path(path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def opportunity(row, adoption, lift, reduction):
    """Return rounded annual revenue and savings in USD for one scenario."""
    gdp = float(row["gdp_usd"])
    services = float(row["services_pct"]) / 100
    reach = float(row["internet_pct"]) / 100
    if not math.isfinite(gdp) or gdp <= 0:
        raise ValueError("GDP must be a positive finite amount")
    if not all(0 <= x <= 1 for x in (services, reach, adoption, lift, reduction)):
        raise ValueError("Check percentages and fractions")
    adopted = gdp * services * adoption
    revenue = adopted * 0.45 * reach * lift
    savings = adopted * 0.55 * (0.5 + 0.5 * reach) * reduction
    # The index adds the two rounded channels, not the rounded raw sum.
    return round(revenue), round(savings)


def verify(rows):
    """Check the published snapshot. This does not re-estimate risk scores."""
    if len(rows) != 35 or any(len({r[k] for r in rows}) != 35
                              for k in ("code", "slug", "territory")):
        raise ValueError("Expected 35 distinct entries")
    if Counter(r["status"] for r in rows) != STATUS:
        raise ValueError("Unexpected mix of score types")
    measured = [float(r["services_pct"]) for r in rows if r["services_year"] != "median"]
    if len(measured) != 24:
        raise ValueError("Expected 24 measured services shares")
    totals = Counter()
    for row in rows:
        code = row["code"]
        if row["services_year"] == "median" and not math.isclose(
                float(row["services_pct"]), median(measured), abs_tol=1e-10):
            raise ValueError(f"{code}: check the imputed share")
        available = int(row["available"])
        if not 0 <= int(row["risk_score"]) <= 100 or not 0 <= available <= 9:
            raise ValueError(f"{code}: risk fields out of range")
        if row["status"] == "current" and available < 7:
            raise ValueError(f"{code}: too few inputs for a current score")
        expected = "2026-10-06" if row["status"] == "carried-forward" else "2026-12-07"
        if row["score_date"] != expected:
            raise ValueError(f"{code}: check score date")
        for key, assumptions in ASSUMPTIONS.items():
            value = sum(opportunity(row, *assumptions))
            if value != int(row[key + "_usd"]):
                raise ValueError(f"{code}: {key} scenario differs by {value - int(row[key + '_usd'])} USD")
            totals[key] += value
    if totals != TOTALS:
        raise ValueError(f"Regional totals changed: {dict(totals)}")
    return dict(totals)


if __name__ == "__main__":
    print("Annual gross opportunity in USD", verify(load_rows()))
    print("Checked 105 scenario totals and risk metadata. Risk scores were not recalculated.")
