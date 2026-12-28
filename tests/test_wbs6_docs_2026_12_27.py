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


def test_changelog_v3140_note_names_the_departures_and_the_unranked_frontier():
    # Finding 2 (val-r1): the counts are recomputed from the committed data
    # (site/data/changelog.json v3.14.0 "removed"; data/scores.json
    # v3.listedIndicative) so the literal note cannot silently drift.
    note = changelog.RELEASE_NOTES["v3.14.0"]
    assert "Claude Opus 5.6" in note and "no VulcanBench Frontier v4 row" in note
    word = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 11: "eleven"}
    cl = json.loads((ROOT / "site/data/changelog.json").read_text())
    removed = next(v for v in cl["versions"] if v["version"] == "v3.14.0")["removed"]
    assert f"{len(removed)} configurations" in note
    # Val-r2 #2: the removed configurations split into those that left the
    # cohort (absent from data/scores.json models) and those kept one more
    # release as listed stubs (present in models and in
    # v3.listedIndicative); recomputed from the committed data here.
    scores = json.loads((DATA / "scores.json").read_text())
    current_slugs = {changelog.slugify(m["id"]) for m in scores["models"]}
    left = [s for s in removed if s not in current_slugs]
    stubs = [s for s in removed if s in current_slugs]
    assert sorted(left + stubs) == sorted(removed)
    assert (len(left), len(stubs)) == (6, 5), (left, stubs)
    assert f"{word[len(left)]} left the cohort under O145" in note
    assert f"{word[len(stubs)]} stay one more release as listed stubs with no AA leaves" in note
    listed_slugs = {changelog.slugify(x["id"]) for x in scores["v3"]["listedIndicative"]}
    assert set(stubs) <= listed_slugs, stubs
    assert not set(left) & listed_slugs, left
    groups = [
        ("Claude Haiku 5.5", [s for s in left if s.startswith("claude-haiku-5-5")]),
        ("Claude Opus 5.5", [s for s in left if s == "claude-opus-5-5"]),
        ("GPT-6.1 Sol (medium)", [s for s in left if s == "gpt-6-1-sol-medium"]),
        ("GPT-6 Luna (xhigh)", [s for s in left if s == "gpt-6-luna-xhigh"]),
        ("GPT-6.1 Sol", [s for s in stubs if s == "gpt-6-1-sol"]),
        ("GPT-6.2 Astra", [s for s in stubs if s.startswith("gpt-6-2-astra")]),
    ]
    assert sum(len(ids) for _, ids in groups) == len(removed)
    for name, ids in groups:
        assert ids, name
        if len(ids) > 1:
            assert f"{name} ({word[len(ids)]} efforts)" in note, name
        else:
            assert name in note, name
    # The bare stub "GPT-6.1 Sol" must appear in the stubs clause, not only
    # as a prefix of the departed "(medium)" configuration.
    assert "(GPT-6.1 Sol, GPT-6.2 Astra (four efforts); E370)" in note
    listed = scores["v3"]["listedIndicative"]
    frontier56 = [x for x in listed if x["id"].startswith(("claude-opus-5-6", "claude-sonnet-5-6"))]
    assert frontier56 and all(x["missing"] == ["vulcanBench"] for x in frontier56)
    assert f"({word[len(frontier56)]} configurations" in note
    assert "listed, not ranked" in note
    astra63 = [x for x in listed if x["id"].startswith("gpt-6.3-astra")]
    assert astra63 and all("vulcanBench" in x["missing"] for x in astra63)
    assert "GPT-6.3 Astra" in note
    top = max((m for m in scores["models"] if m.get("intelligenceIndex") is not None), key=lambda m: m["intelligenceIndex"])
    assert top["id"].startswith("claude-opus-5-6"), top["id"]
    assert "top of AA's Intelligence Index" in note


def test_changelog_v3140_note_distinguishes_leaving_the_ranking_from_leaving_the_cohort():
    # Val-r2 #2: five of the configurations that left the ranking are still
    # cohort rows, kept one more release as listed stubs (E370, O145), so
    # the note must not say all of them left the cohort.
    note = changelog.RELEASE_NOTES["v3.14.0"]
    assert "leaving the cohort" not in note
    assert "leaving the ranking" in note
    assert "listed stubs" in note
    assert "no AA leaves" in note
    word = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}
    cl = json.loads((ROOT / "site/data/changelog.json").read_text())
    removed = next(v for v in cl["versions"] if v["version"] == "v3.14.0")["removed"]
    scores = json.loads((DATA / "scores.json").read_text())
    current_slugs = {changelog.slugify(m["id"]) for m in scores["models"]}
    left = [s for s in removed if s not in current_slugs]
    stubs = [s for s in removed if s in current_slugs]
    assert len(left) + len(stubs) == len(removed)
    assert (len(left), len(stubs)) == (6, 5), (left, stubs)
    assert f"{len(removed)} configurations leaving the ranking" in note
    assert f"{word[len(left)]} left the cohort under O145" in note
    assert f"{word[len(stubs)]} stay one more release as listed stubs" in note
    listed_slugs = {changelog.slugify(x["id"]) for x in scores["v3"]["listedIndicative"]}
    assert set(stubs) <= listed_slugs, stubs
    assert not set(left) & listed_slugs, left
    assert "GPT-6.1 Sol (medium)" in note
    assert "(GPT-6.1 Sol, GPT-6.2 Astra (four efforts); E370)" in note

def test_changelog_historic_entries_carry_their_release_dates_and_dimensions():
    # Finding 8a (val-r1): v3.11.0/v3.12.0/v3.13.0 are historic records whose
    # dates and dimension counts are on the repository record (each release's
    # release.py DATE and its committed site/data/changelog.json).
    history = json.loads((DATA / "ranking_history_v1.5.json").read_text())
    current = {"version": "v3.14.0", "dateIso": "2026-12-28", "dateHuman": "December 28, 2026",
               "modelCount": 0, "dimensionCount": 11, "ranks": {}}
    by_version = {v["version"]: v for v in changelog.build_changelog(history, current, {})["versions"]}
    assert by_version["v3.11.0"]["date"] == "December 8, 2026"
    assert by_version["v3.12.0"]["date"] == "December 17, 2026"
    assert by_version["v3.13.0"]["date"] == "December 17, 2026"
    assert by_version["v3.13.0"]["dimensions"] == 11
    assert by_version["v3.11.0"]["dimensions"] == by_version["v3.12.0"]["dimensions"] == 11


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

def test_emitter_high_tier_livebench_release_is_2026_11_06_o67_o211():
    # L10: render the emitter's text directly (not committed methodology.md,
    # which only changes at regeneration).
    from valuerank import emit_docs as ed
    text = ed.methodology(ed.Facts(ROOT / "data"))
    assert "release 2026-11-06, O67, O211" in text
    assert "release 2026-10-23, O67" not in text
