"""Independent allowance measurements: loader, ranges, labels and the route match (valuerank.plan_allowances)."""

import json

import pytest

from valuerank import plan_allowances as pa
from valuerank.paths import DATA

ENTRY = {
    "plan": "P", "provider": "X", "planFeeUsd": 200,
    "measurements": [
        {"measurer": "A", "evidenceClass": "controlled_account_measurement", "reportDate": "2030-01-05",
         "weeklyEquivalentUsd": {"low": 1700, "high": 1800}, "impliedMonthlyMultiple": {"low": 34.0, "high": 36.0}},
        {"measurer": "B", "evidenceClass": "single_seat_measurement", "reportDate": "2029-12-01",
         "weeklyEquivalentUsd": {"low": 1000, "high": 1000}, "impliedMonthlyMultiple": {"low": 20.0, "high": 20.0}},
    ],
}


def test_committed_snapshot_loads_and_is_internally_consistent():
    document = pa.load_allowance_measurements(DATA / "plan_allowance_measurements.json")
    assert [plan["plan"] for plan in document["plans"]] == ["Claude Max 20x", "Claude Max 5x", "Claude Pro", "ChatGPT Pro 200", "Muse Code Power"]  # O234, O235
    for plan in document["plans"]:
        for measurement in plan["measurements"]:
            assert measurement["evidenceClass"] in document["evidenceClasses"]
            assert measurement["weeklyEquivalentUsd"]["low"] <= measurement["weeklyEquivalentUsd"]["high"]
            assert measurement["impliedMonthlyMultiple"]["low"] <= measurement["impliedMonthlyMultiple"]["high"]
            assert (measurement["sourceUrl"].startswith("https://") or measurement["sourceUrl"].startswith("research/")) and measurement["reportDate"]


def test_loader_rejects_malformed_documents(tmp_path):
    path = tmp_path / "allowances.json"
    path.write_text(json.dumps({"plans": "no"}))
    with pytest.raises(ValueError, match="plans list"):
        pa.load_allowance_measurements(path)
    path.write_text(json.dumps({"plans": [{"measurements": []}]}))
    with pytest.raises(ValueError, match="invalid allowance plan"):
        pa.load_allowance_measurements(path)
    path.write_text(json.dumps({"plans": [{"plan": "P", "planFeeUsd": 1, "measurements": [{"measurer": "A"}]}]}))
    with pytest.raises(ValueError, match="invalid allowance measurement: P / A"):
        pa.load_allowance_measurements(path)


def test_allowance_range_spans_measurers_and_dates():
    assert pa.allowance_range(ENTRY) == {
        "weeklyUsd": {"low": 1000, "high": 1800}, "monthlyMultiple": {"low": 20.0, "high": 36.0},
        "measurerCount": 2, "earliest": "2029-12-01", "latest": "2030-01-05", "supersededCount": 0, "supersededBy": None,
    }


def test_superseded_measurements_are_listed_but_left_out_of_the_range():
    old = {"measurer": "Old", "evidenceClass": "unverified_report", "reportDate": "2029-01-01", "supersededBy": "the 2029-06 change",
           "weeklyEquivalentUsd": {"low": 5000, "high": 5000}, "impliedMonthlyMultiple": {"low": 100.0, "high": 100.0}}
    plan = {**ENTRY, "measurements": [*ENTRY["measurements"], old]}
    span = pa.allowance_range(plan)
    assert span["weeklyUsd"] == {"low": 1000, "high": 1800} and span["earliest"] == "2029-12-01"
    assert span["supersededCount"] == 1 and span["supersededBy"] == "the 2029-06 change"
    assert pa.range_sentence(plan).endswith("2029-12-01 to 2030-01-05; 1 further figure is listed but not in the range (the 2029-06 change)")
    two = {**ENTRY, "measurements": [*ENTRY["measurements"], old, {**old, "measurer": "Older"}]}
    assert pa.range_sentence(two).endswith("; 2 further figures are listed but not in the range (the 2029-06 change)")
    assert pa.range_sentence({**ENTRY, "changeNote": "Before X."}).endswith("2030-01-05. Before X.")
    scores = {"v3": {"rows": [{"plan": {"routeId": "a"}}, {"plan": None}]}, "v3Tracks": {"max": {"rows": [{"plan": {"routeId": "c"}}]}}}
    assert pa.ranked_route_ids(scores) == {"a", "c"}
    assert pa.ranked_route_ids({}) == set()
    every = {**ENTRY, "measurements": [old]}
    assert pa.allowance_range(every)["supersededCount"] == 0 and pa.allowance_range(every)["measurerCount"] == 1
    assert pa.class_label("unverified_report") == "Unverified report (method not given)"


def test_class_labels():
    assert pa.class_label("controlled_account_measurement") == "Controlled account measurement"
    assert pa.class_label("single_seat_measurement") == "Single-seat measurement"
    assert pa.class_label("odd_class") == "odd class"
    assert pa.class_label(None) == "Unclassified"


def test_route_ids_for_plan_match_on_the_plan_name():
    routes = {"routes": [{"id": "a", "plan": "P"}, {"id": "b", "plan": "Q"}, {"id": "c", "plan": "P"}, {"id": "d"}]}
    assert pa.route_ids_for_plan(ENTRY, routes) == ["a", "c"]


def test_format_span_collapses_equal_bounds():
    assert pa.format_span({"low": 1000, "high": 1700}, money=True) == "$1,000 to $1,700"
    assert pa.format_span({"low": 1751, "high": 1751}, money=True) == "$1,751"
    assert pa.format_span({"low": 20.0, "high": 34.5}) == "20.0× to 34.5×"
    assert pa.format_span({"low": 10.42, "high": 10.42}) == "10.4×"


def test_range_sentence_collapses_equal_bounds_and_counts_measurers():
    assert pa.range_sentence(ENTRY) == "P: $1,000 to $1,800 per week (20.0× to 36.0× the $200 fee) across 2 measurers, 2029-12-01 to 2030-01-05"
    single = {**ENTRY, "measurements": ENTRY["measurements"][1:]}
    assert pa.range_sentence(single) == "P: $1,000 per week (20.0× the $200 fee) from 1 measurer, 2029-12-01"
