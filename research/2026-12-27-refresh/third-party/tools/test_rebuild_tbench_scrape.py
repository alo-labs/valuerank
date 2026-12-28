"""WBS 3-0: tests for the rebuilt tbench.ai 4.1 scrape file.

The rebuild script (rebuild_tbench_scrape.py) writes
tbench/tbench-scrape-2026-12-26.json from tbench/rendered-v41-rows.txt.
These tests assert the 7-cell header shape build_tb4 expects, that every
row's rate/cost cells pass build_tb4's parsers, and that every rendered
rate and +/- half-width agrees with the HTML payload (rows-v41.json) to
within 0.05 (+1e-9) on the join key (f"{model} ({effort})", agent) built
from the payload's separate fields. No round(x, 1) comparison is used.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

from valuerank.build_tb4 import parse_cost, parse_rate

ROOT = Path(__file__).resolve().parents[4]
TBENCH_DIR = ROOT / "research" / "2026-12-27-refresh" / "third-party" / "tbench"
TOOLS_DIR = ROOT / "research" / "2026-12-27-refresh" / "third-party" / "tools"
SCRIPT = TOOLS_DIR / "rebuild_tbench_scrape.py"
OUTPUT = TBENCH_DIR / "tbench-scrape-2026-12-26.json"
RENDERED = TBENCH_DIR / "rendered-v41-rows.txt"
PAYLOAD = TBENCH_DIR / "rows-v41.json"

HEADER = ["RANK", "MODEL", "AGENT", "RESOLUTION RATE", "RELEASE DATE", "TOKENS", "COST"]
TOL = 0.05 + 1e-9


def _load_output() -> dict:
    assert SCRIPT.exists(), f"rebuild script does not exist yet: {SCRIPT}"
    assert OUTPUT.exists(), f"rebuilt scrape does not exist yet: {OUTPUT}"
    return json.loads(OUTPUT.read_text(encoding="utf-8"))


def test_rebuilt_scrape_header_and_fields():
    doc = _load_output()
    rows = doc["rows"]
    assert rows[0] == HEADER
    assert len(rows) - 1 == 63
    assert doc["scrapedAt"] == "2026-12-26T23:20:35.777Z"
    assert doc["finalUrl"] == "https://www.tbench.ai/?version=4.1"
    rendered_sha256 = hashlib.sha256(RENDERED.read_bytes()).hexdigest()
    assert "rendered-v41-rows.txt" in doc["captureMethod"]
    assert rendered_sha256 in doc["captureMethod"]
    assert "rebuilt" in doc["captureMethod"].lower()


def test_every_row_has_seven_cells_passing_build_tb4_parsers():
    doc = _load_output()
    for index, row in enumerate(doc["rows"][1:], 1):
        assert len(row) == 7, f"row {index} has {len(row)} cells: {row!r}"
        parse_rate(row[3])
        parse_cost(row[6])


def test_rendered_rows_match_payload_within_tolerance():
    doc = _load_output()
    payload = json.loads(PAYLOAD.read_text(encoding="utf-8"))["rows"]
    by_key = {
        (f"{row['model']} ({row['effort']})", row["agent"]): row for row in payload
    }
    misses = []
    for row in doc["rows"][1:]:
        _rank, model, agent, rate, _date, _tokens, _cost = row
        key = (model, agent)
        if key not in by_key:
            misses.append(key)
            continue
        rendered_rate_pct, rendered_half_width = parse_rate(rate)
        rendered_rate_pct = rendered_rate_pct * 100
        payload_row = by_key[key]
        assert abs(rendered_rate_pct - payload_row["accuracy"]) <= TOL, (
            f"rate mismatch for {key}: rendered {rendered_rate_pct} "
            f"vs payload {payload_row['accuracy']}"
        )
        assert abs(rendered_half_width - payload_row["ci95"]) <= TOL, (
            f"half-width mismatch for {key}: rendered {rendered_half_width} "
            f"vs payload {payload_row['ci95']}"
        )
    assert misses == [], f"rendered rows with no payload key: {misses}"

def test_every_payload_group_best_effort_is_rendered():
    # Reverse completeness: for each (model, agent) group in payload, the
    # best-effort (max accuracy) row must be rendered.
    doc = _load_output()
    payload = json.loads(PAYLOAD.read_text(encoding="utf-8"))["rows"]
    rendered = {(row[1], row[2]) for row in doc["rows"][1:]}
    groups = {}
    for row in payload:
        key = (row["model"], row["agent"])
        if key not in groups or row["accuracy"] > groups[key]["accuracy"]:
            groups[key] = row
    for (model, agent), best in groups.items():
        rendered_key = (f"{model} ({best['effort']})", agent)
        assert rendered_key in rendered, f"best payload row not rendered: {rendered_key}"
