"""Compare temperature trends under two geographic coverage rules."""
import argparse
import csv
import json
import math
from itertools import combinations
from pathlib import Path
from statistics import mean, median

ROOT = Path(__file__).resolve().parent
YEARS = list(range(1961, 2023))


def annual(rows):
    complete = [row for row in rows if None not in row]
    if not complete:
        raise ValueError("No complete series")
    result = []
    for i, year in enumerate(YEARS):
        observed = [r[i] for r in rows if r[i] is not None]
        result.append({"year": year, "available_n": len(observed),
                       "available": round(median(observed), 6),
                       "fixed": round(median(r[i] for r in complete), 6)})
    return {"total": len(rows), "complete": len(complete), "annual": result}


def prepare(path):
    rows, ids = [], set()
    with path.open(encoding="utf-8-sig", errors="replace", newline="") as f:
        for record in csv.DictReader(f):
            key = record["ISO3"].strip()
            if not key or key in ids or record["Unit"] != "Degree Celsius":
                raise ValueError("Unexpected key or unit")
            if "1951-1980" not in record["Indicator"]:
                raise ValueError("Unexpected reference period")
            ids.add(key)
            fields = [record[f"F{year}"].strip() for year in YEARS]
            row = [float(x) if x else None for x in fields]
            if not all(v is None or math.isfinite(v) for v in row):
                raise ValueError("Non-finite anomaly")
            rows.append(row)
    return annual(rows)


def trend(values):
    slopes = [(values[j] - values[i])/(j-i) for i, j in combinations(range(len(values)), 2)]
    return round(10*median(slopes), 4)


def report(data):
    rows = data["annual"]
    if [r["year"] for r in rows] != YEARS:
        raise ValueError("Expected one record per calendar year in order")
    if not all(0 < data["complete"] <= r["available_n"] <= data["total"] for r in rows):
        raise ValueError("Coverage is inconsistent")
    result = {}
    for key in ("fixed", "available"):
        series = [r[key] for r in rows]
        result[key] = {"slope_per_decade": trend(series)}
        for width in (5, 10, 15):
            change = mean(series[-width:]) - mean(series[:width])
            result[key][f"change_{width}yr_windows"] = round(change, 4)
    return result


def save(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2, allow_nan=False) + "\n",
                             encoding="utf8", newline="\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path)
    args = parser.parse_args()
    if args.source:
        data = prepare(args.source)
        save("summary.json", data)
    else:
        data = json.loads((ROOT / "summary.json").read_text())
    results = report(data)
    save("results.json", results)
    from chart import figure
    (ROOT / "comparison.svg").write_text(figure(data["annual"]), encoding="utf8", newline="\n")
    counts = [row["available_n"] for row in data["annual"]]
    print(data["total"], data["complete"], min(counts), max(counts), results)
