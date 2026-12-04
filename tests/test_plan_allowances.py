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
    assert [plan["plan"] for plan in document["plans"]] == ["Claude Max 20x", "ChatGPT Pro 200"]
    for plan in document["plans"]:
        for measurement in plan["measurements"]:
            assert measurement["evidenceClass"] in document["evidenceClasses"]
            assert measurement["weeklyEquivalentUsd"]["low"] <= measurement["weeklyEquivalentUsd"]["high"]
            assert measurement["impliedMonthlyMultiple"]["low"] <= measurement["impliedMonthlyMultiple"]["high"]
            assert measurement["sourceUrl"].startswith("https://") and measurement["reportDate"]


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
        "measurerCount": 2, "earliest": "2029-12-01", "latest": "2030-01-05",
    }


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
    assert pa.format_span({"low": 20.0, "high": 34.5}) == "20× to 34.5×"
    assert pa.format_span({"low": 10.42, "high": 10.42}) == "10.42×"


def test_range_sentence_collapses_equal_bounds_and_counts_measurers():
    assert pa.range_sentence(ENTRY) == "P: $1,000 to $1,800 per week (20× to 36× the $200 fee) across 2 measurers, 2029-12-01 to 2030-01-05"
    single = {**ENTRY, "measurements": ENTRY["measurements"][1:]}
    assert pa.range_sentence(single) == "P: $1,000 per week (20× the $200 fee) from 1 measurer, 2029-12-01"
