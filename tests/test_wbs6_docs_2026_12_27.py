"""WBS 6 (PLAN rev 50) docs/version tests: METHODOLOGY_VERSION 3.12.0, the
v3.13.0 previous-coverage pin (O166), the v3.14.0 changelog entry, the ledger
E367-E379 sections, runbook section 1 after WBS 2.4, and the next-refresh
record in the research README.

Expected previous-coverage values are literals derived from
``git show c69cd76e5880f2bde3f041ce70515d4320dcd4ec:data/scores.json``
rankingCoverage (v3: ranked 29/38, v3Tracks.max: 8/38, v3Tracks.aicd: 14/38),
not a git call at test time, so the test stays self-contained on a shallow
checkout (see decisions D-3a-r2).
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from valuerank.paths import DATA
from valuerank.site import changelog
from valuerank.value_v3 import METHODOLOGY_VERSION

ROOT = Path(__file__).resolve().parents[1]
LEDGER = ROOT / "research/2026-10-19-methodology-codesign/ledger.md"
RESEARCH_README = ROOT / "research/2026-10-19-methodology-codesign/README.md"
RUNBOOK = ROOT / "docs/refresh-and-release.md"


def test_methodology_version_is_3_12_0():
    assert METHODOLOGY_VERSION == "3.12.0"


def test_previous_coverage_is_v3130_and_matches_commit_ranking_coverage():
    pin = json.loads((DATA / "previous_ranking_coverage.json").read_text())
    assert pin["version"] == "v3.13.0", pin["version"]
    assert pin["tracks"] == {
        "max": {"ranked": 8, "cohort": 38, "share": 0.21052631578947367},
        "aicd": {"ranked": 14, "cohort": 38, "share": 0.3684210526315789},
        "common": {"ranked": 29, "cohort": 38, "share": 0.7631578947368421},
    }
    assert "c69cd76e5880f2bde3f041ce70515d4320dcd4ec" in pin["source"]
    assert "#46" in pin["source"]


def test_changelog_v3140_entry_with_rehearsal_figures():
    note = changelog.RELEASE_NOTES["v3.14.0"]
    for text in ("2026-12-27", "v5.1.1", "a15", "FrontierPhysics", "E368", "E370",
                 "20 of 41", "29", "5 of 41", "withheld", "O187", "10 of 41", "14"):
        assert text in note, text
    source = (ROOT / "valuerank/site/changelog.py").read_text()
    assert "# FORECAST" not in source
    assert "will be re-frozen as a15" not in note
    assert "anchors re-frozen as a15" in note
    assert "(a15 re-freeze)" not in note
    assert "v3.14.0" not in changelog.VERSION_DATES


def test_ledger_e367_e379_under_v3140_draft_r249_heading():
    text = LEDGER.read_text()
    assert "v3.14.0, draft r249" in text
    for eid in ("E367", "E368", "E369", "E370", "E371", "E372", "E373", "E374",
                "E375", "E376", "E377", "E378", "E379"):
        assert f"### {eid}" in text, eid
    assert "owner delegation 2026-12-26 under project instructions v9" in text
    assert "pending owner ratification" in text
    sections = re.split(r"(?=^### E\d+)", text, flags=re.M)
    by_id = {s.split()[1]: s for s in sections if s.startswith("### E")}
    # F2: every section that lacked one gains a plain "- Alternative:" bullet
    for eid in ("E368", "E369", "E370", "E371", "E373", "E374", "E375", "E376", "E377"):
        assert "- Alternative:" in by_id[eid], eid
    # F7: E376 section carries its actual not-confirmed wording
    assert "The O215 overlap reason is not kept" in by_id["E376"]
    # F7: E377 id is pinned in the ledger text
    assert "openai-gpt-6-3-astra-banded-2026-12-27" in text
    # F3: E375 citation corrected and provider strings named as PLAN states them
    assert "research/2026-12-27-refresh/plan/freshness/DECISIONS-PENDING.md" in by_id["E375"]
    assert '"OpenCode" record provider' in by_id["E375"]
    assert '"OpenCode Go (O198)" search label' in by_id["E375"]
    # F2-residual: Alternative bullets carry only supporting citations
    alt368 = [l for l in by_id["E368"].splitlines() if l.startswith("- Alternative:")]
    assert alt368 and "D-E376" not in alt368[0]
    alt370 = [l for l in by_id["E370"].splitlines() if l.startswith("- Alternative:")]
    assert alt370 and "D-units" not in alt370[0]
    alt375 = [l for l in by_id["E375"].splitlines() if l.startswith("- Alternative:")]
    assert alt375 and "retire" in alt375[0] and "DeepSeek 1017" in alt375[0]


def test_runbook_section1_no_stale_notes_sentences():
    text = RUNBOOK.read_text()
    assert "do not record notes yet" not in text
    assert "DECLINED_NOTE" not in text
    assert "cost-chart legend via `declinedTasksMeaning`, WBS 2.4; page and Coding Agent Index notes via O103" in text


def test_research_readme_records_next_refresh_holiday_promotion_end():
    text = RESEARCH_README.read_text()
    assert "2027-01-03" in text
    assert "holiday promotion" in text.lower()
    # F4/F7: N1 record reshaped to {provider,type,date,record}; substring parses
    m = re.search(r"`(\{[^\`]*\"provider\"[^\`]*\})`", text)
    assert m, "N1 typed record not found"
    rec = json.loads(m.group(1))
    assert set(rec.keys()) == {"provider", "type", "date", "record"}, rec.keys()
    assert rec["provider"] == "Anthropic" and rec["date"] == "2027-01-03"
