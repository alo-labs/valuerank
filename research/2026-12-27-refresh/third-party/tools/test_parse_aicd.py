"""WBS 1.5 (E376): parse_aicd binds the five O236 project columns by <thead>
header text (not position) in both layout branches, and records every other
project column as excluded with its header text.

Run: python3 -m pytest research/2026-12-27-refresh/third-party/tools/test_parse_aicd.py -q
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

TOOLS_DIR = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("parse_aicd", TOOLS_DIR / "parse_aicd.py")
_parse_aicd = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(_parse_aicd)
parse = _parse_aicd.parse

NEW_AICD = TOOLS_DIR.parent / "aicd"
OLD_AICD = TOOLS_DIR.parents[2] / "2026-12-17-ember-1-1-admission" / "third-party" / "aicd"

LAR = "Laravel Code Quality (max 10)"
REA = "React-TS Code Quality (max 10)"
PY = "Python Code Quality (max 20)"
SPD = "Improve-Speed (max 20)"
BUG_FINDING = "Bug Finding Test (max 20)"
BUG_FIXING = "Bug Fixing Test (max 20)"
GO = "Go Code Quality (max 20)"
EDGE = "Edge-case Testing (4 projects, max 20)"

# Field values used in the synthetic rows (distinct per project so a positional
# mix-up is visible): laravel 9, react 8, bug 7, python 6, speed 5, edge 4.
EXPECTED = {"laravel": "9", "react": "8", "python": "6", "speed": "5", "bug": "7", "edge": "4"}
OLD_ORDER = [LAR, REA, BUG_FINDING, PY, SPD, EDGE]
OLD_VALUES = ["9", "8", "7", "6", "5", "4"]
NEW_ORDER = [LAR, REA, PY, SPD, BUG_FIXING, EDGE]
NEW_VALUES = ["9", "8", "6", "5", "7", "4"]


def make_html(project_headers, project_values, *, with_thead=True, penalty="0"):
    assert len(project_headers) == len(project_values)
    n = len(project_headers)
    thead = ""
    if with_thead:
        thead = (
            "<thead><tr>"
            '<th rowspan="2">#</th><th rowspan="2">Model</th>'
            '<th rowspan="2">Total points (max 20)</th>'
            '<th rowspan="2">Avg cost per prompt</th>'
            '<th rowspan="2">Avg time per prompt</th>'
            '<th rowspan="2">Video</th><th rowspan="2">Tested with</th>'
            f'<th colspan="{n}">Points per project</th>'
            '<th rowspan="2">Penalty</th></tr><tr>'
            + "".join(f"<th>{h}</th>" for h in project_headers)
            + "</tr></thead>"
        )
    cells = [
        "<td>1</td>",
        '<td><a href="https://aicodingdaily.com/model/x">Model X</a></td>',
        "<td>47</td>",
        "<td>$1.00</td>",
        "<td>01:00</td>",
        "<td></td>",
        '<td><time datetime="2026-12-01" title="December 1, 2026">2 weeks ago</time> Harness A</td>',
    ]
    cells += [f"<td>{v}</td>" for v in project_values]
    cells.append(f"<td>{penalty}</td>")
    return (
        f"<html><body><table>{thead}<tbody>"
        f'<tr wire:key="row-1" data-model-family-id="7">{"".join(cells)}</tr>'
        "</tbody></table></body></html>"
    )


def fields(row):
    return {k: row[k] for k in ("laravel", "react", "python", "speed", "bug", "edge")}


def test_old_order_binds_by_header_and_records_excluded():
    rows = parse(make_html(OLD_ORDER, OLD_VALUES))
    assert fields(rows[0]) == EXPECTED
    assert rows[0]["excludedProjects"] == [{"header": BUG_FINDING, "value": "7"}]
    assert rows[0]["penalty"] == "0"


def test_new_order_binds_by_header_without_layout_flag():
    # The reordered (2026-12-26) thead must parse correctly with no flag at all:
    # binding is by header text, not position and not by --layout.
    rows = parse(make_html(NEW_ORDER, NEW_VALUES))
    assert fields(rows[0]) == EXPECTED
    assert rows[0]["excludedProjects"] == [{"header": BUG_FIXING, "value": "7"}]
    assert rows[0]["penalty"] == "0"


def test_layout_flag_does_not_change_header_binding():
    html = make_html(NEW_ORDER, NEW_VALUES)
    assert parse(html, reordered_cols=True) == parse(html, reordered_cols=False) == parse(html)


def test_missing_o236_header_fails():
    # Python replaced by an unknown project: the five O236 columns cannot all
    # be bound, so parsing must fail loudly instead of binding by position.
    headers = [LAR, REA, BUG_FIXING, GO, SPD, EDGE]
    with pytest.raises(ValueError, match="Python"):
        parse(make_html(headers, NEW_VALUES))


def test_extra_project_column_recorded_as_excluded():
    # A seventh project column (Go) must be recorded as excluded alongside the
    # bug column, and must not shift the header-bound O236 fields or penalty.
    headers = [LAR, REA, PY, SPD, BUG_FIXING, GO, EDGE]
    values = ["9", "8", "6", "5", "7", "3", "4"]
    rows = parse(make_html(headers, values))
    assert fields(rows[0]) == EXPECTED
    assert rows[0]["excludedProjects"] == [
        {"header": BUG_FIXING, "value": "7"},
        {"header": GO, "value": "3"},
    ]
    assert rows[0]["penalty"] == "0"


def test_headerless_legacy_fallback_old_order():
    # No <thead>: the pre-reorder positional layout is kept, with no excluded
    # project columns to record.
    rows = parse(make_html(OLD_ORDER, OLD_VALUES, with_thead=False))
    assert fields(rows[0]) == EXPECTED
    assert rows[0]["excludedProjects"] == []


def test_captures_five_o236_identical_and_sixth_differs():
    """Value-level test across the two archived captures (E376).

    Over the (model, harness) rows both captures share, each parsed O236 field
    must equal the cell at that capture's header position in its own rawCells,
    the five O236 values must be identical between captures, and the sixth
    (excluded) column is reported: how many shared rows differ there.
    """
    old_rows = parse((OLD_AICD / "leaderboard-allrows.html").read_text(encoding="utf-8"))
    new_rows = parse((NEW_AICD / "leaderboard-allrows.html").read_text(encoding="utf-8"))
    old_by_key = {(r["model"], r["harness"]): r for r in old_rows}
    new_by_key = {(r["model"], r["harness"]): r for r in new_rows}
    shared = sorted(set(old_by_key) & set(new_by_key))

    # rawCells positions read from each capture's <thead> (14 cells: 7 fixed,
    # 6 project, penalty). Old order: Laravel, React-TS, Bug Finding, Python,
    # Improve-Speed, Edge-case. New order: Laravel, React-TS, Python,
    # Improve-Speed, Bug Fixing, Edge-case.
    o236_index = {"laravel": (7, 7), "react": (8, 8), "python": (10, 9), "speed": (11, 10), "edge": (12, 12)}
    old_bug_index, new_bug_index = 9, 11

    five_mismatch = []
    sixth_differs = []
    for key in shared:
        old_row, new_row = old_by_key[key], new_by_key[key]
        for field, (old_idx, new_idx) in o236_index.items():
            if old_row[field] != old_row["rawCells"][old_idx] or new_row[field] != new_row["rawCells"][new_idx]:
                five_mismatch.append((key, field, "field!=rawCells"))
            elif old_row[field] != new_row[field]:
                five_mismatch.append((key, field, old_row[field], new_row[field]))
        old_excluded = old_row["excludedProjects"]
        new_excluded = new_row["excludedProjects"]
        assert old_excluded == [{"header": BUG_FINDING, "value": old_row["rawCells"][old_bug_index]}], key
        assert new_excluded == [{"header": BUG_FIXING, "value": new_row["rawCells"][new_bug_index]}], key
        if old_excluded[0]["value"] != new_excluded[0]["value"]:
            sixth_differs.append(key)

    assert len(shared) == 73, f"shared (model, harness) rows: {len(shared)}"
    assert five_mismatch == [], f"five-column mismatches ({len(five_mismatch)}): {five_mismatch[:5]}"
    assert len(sixth_differs) == 73, (
        f"sixth column differs in {len(sixth_differs)} of {len(shared)} shared rows"
    )

def make_single_row_thead_html(project_headers, project_values, *, penalty="0"):
    # Single <thead> row: 7 fixed headers, project headers, trailing Penalty.
    headers = ["#", "Model", "Total", "Cost", "Time", "Video", "Tested"] + list(project_headers) + ["Penalty"]
    thead = "<thead><tr>" + "".join(f"<th>{h}</th>" for h in headers) + "</tr></thead>"
    cells = [
        "<td>1</td>",
        '<td><a href="https://aicodingdaily.com/model/x">Model X</a></td>',
        "<td>47</td>", "<td>$1.00</td>", "<td>01:00</td>", "<td></td>",
        '<td><time datetime="2026-12-01" title="December 1, 2026">2 weeks ago</time> Harness A</td>',
    ]
    cells += [f"<td>{v}</td>" for v in project_values]
    cells.append(f"<td>{penalty}</td>")
    return (
        f"<html><body><table>{thead}<tbody>"
        f'<tr wire:key="row-1" data-model-family-id="7">{"".join(cells)}</tr>'
        "</tbody></table></body></html>"
    )

def test_single_row_thead_penalty_not_a_project():
    rows = parse(make_single_row_thead_html(NEW_ORDER, NEW_VALUES, penalty="3"))
    assert fields(rows[0]) == EXPECTED
    assert rows[0]["penalty"] == "3"
    assert rows[0]["excludedProjects"] == [{"header": BUG_FIXING, "value": "7"}]

def test_duplicate_o236_header_fails():
    headers = [LAR, REA, PY, SPD, BUG_FIXING, LAR, EDGE]
    with pytest.raises(ValueError, match="Laravel"):
        parse(make_html(headers, NEW_VALUES + ["9"]))
