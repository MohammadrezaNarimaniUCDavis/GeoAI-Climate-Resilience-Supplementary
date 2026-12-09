"""Validate internal arithmetic of the supplied aggregate audit tables."""
from pathlib import Path
import csv
ROOT = Path(__file__).resolve().parent
def read(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def check():
    indicators = {r["indicator"]: int(r["studies"]) for r in read("audit_indicators.csv")}
    for r in read("audit_indicators.csv"):
        assert round(100 * int(r["studies"]) / int(r["denominator"]), 1) == float(r["percent"])
    assert sum(int(r["records"]) for r in read("figure_02_context_corpus.csv")) == 37
    assert sum(int(r["studies"]) for r in read("figure_03_uncertainty.csv")) == 16
    for r in read("figure_04_model_hazard_counts.csv"):
        assert sum(int(v) for k, v in r.items() if k not in ("hazard", "model_tag_total")) == int(r["model_tag_total"])
    group = read("figure_07_group_holdouts.csv")
    for test in ("Event", "Time", "Region", "Sensor"):
        assert sum(int(r["studies"]) for r in group if r["test"] == test) == indicators["Headline held-out " + test.lower()]
    for r in group:
        assert abs(100 * int(r["studies"]) / int(r["denominator"]) - float(r["percent"])) < 1e-5
    flood = next(r for r in read("figure_06_holdout_hazard_counts.csv") if r["hazard"] == "Flood")
    mapping = {"Random": "Random", "Event": "New_event", "Region": "New_region", "Time": "New_time", "Sensor": "New_sensor"}
    for r in read("figure_01_flood_headline_tests.csv"):
        assert int(r["studies"]) == int(flood[mapping[r["test"]]])
    for r in read("figure_08_headline_tests.csv"):
        assert round(100 * int(r["studies"]) / 137) == int(r["percent_display"])
    print("PASS: aggregate arithmetic and shared figure values are internally consistent.")
    print("This does not verify the underlying study-level coding.")
if __name__ == "__main__":
    check()
