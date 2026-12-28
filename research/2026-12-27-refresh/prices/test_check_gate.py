"""WBS 3e price gate check: carried stubs (WBS 2.1) must mirror assemble.

TDD for the check_gate.py exit-2 regression ("36 vs 41 pages"):
value_v3.assemble builds ``pages`` from every snapshot entry's
``model.slug`` (stub models included) and calls ``valuation_gate`` for
every configuration with no carried exemption at the gate call site, so
check_gate.py must gate the 5 carried stubs too -- on a stub,
``displayed_prices`` is None and valuation_gate returns
``valuation basis unverified`` ("AA displays no complete price vector").
Expectations are derived from aa-pages.json + the ``carried`` flag, never
from a hardcoded page count, and carried pages are printed, never
silently excluded.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from valuerank import value_v3 as v  # noqa: E402

CHECK_GATE = HERE / "check_gate.py"


def _pages_doc() -> dict:
    return json.loads((ROOT / "research/2026-12-27-refresh/aa/aa-pages.json").read_text(encoding="utf-8"))


def _expected() -> dict:
    return json.loads((HERE / "expected_gate.json").read_text(encoding="utf-8"))


def _registry() -> dict:
    return json.loads((ROOT / "data/price_records.json").read_text(encoding="utf-8"))


def _carried_entries() -> list[dict]:
    return [e for e in _pages_doc()["pages"] if e.get("carried")]


def test_expected_rows_cover_every_aa_page_including_carried():
    pages_doc = _pages_doc()
    page_ids = {e["id"] for e in pages_doc["pages"]}
    rows = _expected()["rows"]
    assert {r["id"] for r in rows} == page_ids, (
        "expected_gate.json rows must cover every aa-pages.json page id "
        "(derived count), with no page silently excluded")
    assert len(rows) == len(page_ids)


def test_carried_rows_mirror_what_assemble_gates():
    # assemble: pages = {page["model"]["slug"]: page["model"] ...} for every
    # snapshot entry, then valuation_gate(page, records joined by aaSlug/
    # aaSlugs, capturedAt) per configuration -- carried stubs included.
    registry = _registry()["records"]
    captured_at = _pages_doc()["capturedAt"]
    rows = {r["id"]: r for r in _expected()["rows"]}
    carried = _carried_entries()
    assert carried, "aa-pages.json must carry the WBS 2.1 stubs (carried: true)"
    for entry in carried:
        row = rows.get(entry["id"])
        assert row is not None, f"no expected_gate row for carried stub {entry['id']}"
        slug = entry["model"]["slug"]
        assert row["aaSlug"] == slug
        mine = [r for r in registry if r.get("aaSlug") == slug or slug in r.get("aaSlugs", [])]
        gate = v.valuation_gate(entry["model"], mine, captured_at)
        # Stub models carry no displayed prices, so the gate cannot verify.
        assert gate["outcome"] == v.GATE_UNVERIFIED, entry["id"]
        assert row["expectedOutcome"] == gate["outcome"], entry["id"]
        assert row["appliedRecordId"] is None, entry["id"]
        assert row["impliedBandTokens"] is None, entry["id"]
        assert "carried" in row["basis"], entry["id"]


def test_check_gate_source_derives_count_not_hardcoded():
    source = CHECK_GATE.read_text(encoding="utf-8")
    assert not re.search(r"\b36\b", source), "check_gate.py must not hardcode the page count"
    assert not re.search(r"\b41\b", source), "check_gate.py must not hardcode the page count"
    assert "carried" in source, "check_gate.py must handle the carried flag explicitly"


def test_check_gate_runs_green_and_prints_carried_stubs():
    proc = subprocess.run(
        [sys.executable, "-I", str(CHECK_GATE)],
        cwd=ROOT, capture_output=True, text=True, timeout=120,
    )
    assert proc.returncode == 0, f"exit {proc.returncode}\n{proc.stdout}\n{proc.stderr}"
    carried_ids = [e["id"] for e in _carried_entries()]
    assert carried_ids, "expected carried stubs in aa-pages.json"
    for cid in carried_ids:
        assert cid in proc.stdout, f"carried stub {cid} not printed (silent exclusion?)"
    assert "carried" in proc.stdout.lower()
