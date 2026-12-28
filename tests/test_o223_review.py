"""O223 review: the report-search clocks, the staged-search figures, the AI Coding Daily Plan-row count and O166's
coverage comparison against the previous release (review H1, H2, M2, M4)."""

from __future__ import annotations

import copy
import json

import pytest

from valuerank import draft_figures as f
from valuerank import emit_docs, value_v3
from valuerank.paths import DATA

SCORES = json.loads((DATA / "scores.json").read_text())
CAPTURE = json.loads((DATA / "aa_frontier_capture.json").read_text())
PLAN = json.loads((DATA / "plan_cost_routes.json").read_text())
FRESHNESS = "the freshness check of 2026-12-03, which re-read limits, prices and metering and searched no reports (O167)"


# --------------------------------------------------------------------------
# emit_docs.report_search_text (review H2)
# --------------------------------------------------------------------------

def test_report_search_text_is_empty_without_both_clocks_or_when_the_freshness_check_is_not_later():
    assert emit_docs.report_search_text({}) == ""
    assert emit_docs.report_search_text({"planResearchClocks": None}) == ""
    assert emit_docs.report_search_text({"planResearchClocks": {"threeStage": "2026-11-26"}}) == ""
    assert emit_docs.report_search_text({"planResearchClocks": {"freshnessCheck": "2026-12-03"}}) == ""
    # A freshness check on or before the staged search adds nothing: the staged search is the latest report search.
    for fresh in ("2026-11-26", "2026-11-20"):
        assert emit_docs.report_search_text({"planResearchClocks": {"threeStage": "2026-11-26", "freshnessCheck": fresh}}) == ""


def test_report_search_text_names_every_listed_cell_when_no_cell_was_searched_later():
    v3 = {"planResearchClocks": {"threeStage": "2026-11-26", "freshnessCheck": "2026-12-03"},
          "planAllowanceCells": [{"modelId": "a", "searchedThrough": "2026-11-26"}, {"modelId": "b", "searchedThrough": None}, {"modelId": "c"}]}
    assert emit_docs.report_search_text(v3) == (
        "; end-user reports were last searched on 2026-11-26 for every cell with a dated search (2 tabulated cells have no dated "
        "search of their own), and each cell's report window ends at its own latest staged search (O161); the 2026-12-03 freshness "
        "check re-read limits, prices and metering and searched no reports (O167)")
    # Confirmation review N5: undated cells are counted, never implied searched; with none the count is left out.
    assert emit_docs.report_search_text({"planResearchClocks": v3["planResearchClocks"]}) == (
        "; end-user reports were last searched on 2026-11-26 for every cell with a dated search, and each cell's report window ends "
        "at its own latest staged search (O161); the 2026-12-03 freshness check re-read limits, prices and metering and searched no "
        "reports (O167)")


def test_report_search_text_names_the_cells_searched_after_the_staged_search_newest_first():
    v3 = {"planResearchClocks": {"threeStage": "2026-11-26", "freshnessCheck": "2026-12-03"},
          "planAllowanceCells": [{"modelId": "gemini-4-neon", "searchedThrough": "2026-12-02"},
                                 {"modelId": "gpt-6.2-sol", "searchedThrough": "2026-12-02"},
                                 {"modelId": "gemini-4-neon", "searchedThrough": "2026-12-02"},  # one model named once per day
                                 {"modelId": "gpt-6.2-astra", "searchedThrough": "2026-11-30"},
                                 {"modelId": "claude-opus-5-5", "searchedThrough": "2026-11-26"}]}
    assert emit_docs.report_search_text(v3) == (
        "; end-user reports were last searched on 2026-12-02 for the gemini-4-neon, gpt-6.2-sol cells, on 2026-11-30 for the "
        "gpt-6.2-astra cells, on 2026-11-26 for every other cell with a dated search, and each cell's report window ends at its "
        "own latest staged search (O161); the 2026-12-03 freshness check re-read limits, prices and metering and searched no "
        "reports (O167)")


# --------------------------------------------------------------------------
# draft_figures.registry_figures: the staged search and what set the cutoff (review H1)
# --------------------------------------------------------------------------

def figures_with_log(log):
    plan = copy.deepcopy(PLAN)
    plan["evidencePolicy"]["searchLog"] = log
    return f.registry_figures(CAPTURE, plan, "2026-12-03")


def log_entries():
    return copy.deepcopy(PLAN["evidencePolicy"]["searchLog"])


def test_the_committed_log_names_the_cutoff_day_freshness_check_as_the_setter_and_the_2026_12_17_staged_search_as_the_source_of_the_stage_figures():
    # v3.14.0 committed log: the latest staged all-provider search is 2026-12-17 (the 2026-12-26/27 entries are
    # single-provider or freshness checks), so it does not set the 2026-12-26 cutoff; the 2026-12-26 freshness
    # check on the cutoff day sets it.
    cutoff = PLAN["evidencePolicy"]["searchCutoff"]
    figures = f.registry_figures(CAPTURE, PLAN, "2026-12-03")
    staged = max(entry["searchedOn"] for entry in log_entries() if value_v3.staged(entry) and value_v3.all_provider(entry))
    assert staged == "2026-12-17" and cutoff == "2026-12-26" and staged < cutoff
    assert figures["evidence.stagedSearch"] == staged
    assert figures["evidence.cutoffSetBy"] == FRESHNESS.replace("2026-12-03", cutoff)
    # The stage figures come from that staged search (four stages), never the stageless freshness check.
    assert figures["evidence.searchStageCount"] == 4
    # The staged-search scenario of the old name stays asserted on the same committed log: with the freshness checks removed the
    # latest staged all-provider search (2026-12-17) is what the figures name, and it sets the cutoff ("that search").
    without_check = figures_with_log([entry for entry in log_entries() if not entry.get("freshnessCheck")])
    assert without_check["evidence.stagedSearch"] == "2026-12-17" and without_check["evidence.cutoffSetBy"] == "that search"
    assert without_check["evidence.searchStageCount"] == figures["evidence.searchStageCount"]


def test_a_freshness_check_after_the_latest_staged_search_is_named_as_the_cutoff_setter():
    # Fixture log preserving the original scenario under the v3.14.0 cutoff: drop every staged all-provider
    # search after 2026-11-26 and move the freshness checks onto the cutoff day, so the latest staged
    # all-provider search is 2026-11-26 and the freshness check (the cutoff) is later and on the cutoff.
    cutoff = PLAN["evidencePolicy"]["searchCutoff"]
    log = [entry for entry in log_entries() if not (value_v3.staged(entry) and value_v3.all_provider(entry) and entry["searchedOn"] > "2026-11-26")]
    log = [dict(entry, searchedOn=cutoff) if entry.get("freshnessCheck") else entry for entry in log]
    figures = figures_with_log(log)
    staged = max(entry["searchedOn"] for entry in log if value_v3.staged(entry) and value_v3.all_provider(entry))
    assert figures["evidence.stagedSearch"] == staged == "2026-11-26" < cutoff
    assert figures["evidence.cutoffSetBy"] == FRESHNESS.replace("2026-12-03", cutoff)
    # The stage figures come from the staged search, never the stageless freshness check.
    assert figures["evidence.searchStageCount"] == 3


def test_without_a_freshness_check_the_staged_search_sets_the_cutoff():
    log = [entry for entry in log_entries() if not entry.get("freshnessCheck")]
    figures = figures_with_log(log)
    # Committed log's latest staged all-provider search is the 2026-12-17 search.
    assert figures["evidence.stagedSearch"] == "2026-12-17"
    assert figures["evidence.cutoffSetBy"] == "that search"


def test_a_freshness_check_no_later_than_the_staged_search_is_not_named():
    log = log_entries()
    # Fixture preserving the original scenario: drop every staged all-provider search after 2026-11-26, then the
    # same stages as an all-provider search on the freshness check's own day (2026-12-03; the check is then not later,
    # so the search set the cutoff). The original code appended this entry to the then-latest log, whose staged search
    # was 2026-11-26; here it is again the latest staged all-provider search.
    log = [entry for entry in log if not (value_v3.staged(entry) and value_v3.all_provider(entry) and entry["searchedOn"] > "2026-11-26")]
    log = [entry for entry in log if entry["searchedOn"] != PLAN["evidencePolicy"]["searchCutoff"]]
    targeted = next(entry for entry in log if entry["searchedOn"] == "2026-12-02")
    entry = {key: value for key, value in copy.deepcopy(targeted).items() if key != "targetedCells"}
    log.append({**entry, "searchedOn": "2026-12-03"})
    assert value_v3.staged(log[-1]) and value_v3.all_provider(log[-1])
    figures = figures_with_log(log)
    assert figures["evidence.stagedSearch"] == "2026-12-03"
    assert figures["evidence.cutoffSetBy"] == "that search"
    # A freshness check before the cutoff (the cutoff then set by another entry) is not named either.
    log = [dict(entry, searchedOn="2026-11-30") if entry.get("freshnessCheck") else entry for entry in log_entries()]
    assert figures_with_log(log)["evidence.cutoffSetBy"] == "that search"


def test_with_no_staged_search_the_cutoff_entry_with_most_stages_supplies_the_figures():
    log = [entry for entry in log_entries() if not value_v3.staged(entry)]
    # A single provider's entry on the cutoff day is never the release's search.
    log.append({"searchedOn": PLAN["evidencePolicy"]["searchCutoff"], "singleProvider": "Google", "stages": [{"stage": "plain web search"}] * 5})
    figures = figures_with_log(log)
    # The freshness check is the only all-provider entry on the cutoff day: it is the fallback, and it is not later than itself.
    assert figures["evidence.stagedSearch"] == PLAN["evidencePolicy"]["searchCutoff"]
    assert figures["evidence.cutoffSetBy"] == "that search"
    assert figures["evidence.searchStageCount"] == 1
    # With no log at all the cutoff itself is the staged-search figure.
    figures = figures_with_log([])
    assert figures["evidence.stagedSearch"] == PLAN["evidencePolicy"]["searchCutoff"]
    assert figures["evidence.cutoffSetBy"] == "that search"


def test_a_stageless_search_is_described_as_a_plain_web_search_of_the_logged_providers():
    figures = figures_with_log([])
    assert (figures["evidence.searchStages"], figures["evidence.searchProviders"]) == ("plain web search", "the providers logged")


# --------------------------------------------------------------------------
# draft_figures.named_figures: Plan rows resting on AI Coding Daily reports (review M2)
# --------------------------------------------------------------------------

def test_plan_aicd_rows_count_only_selected_routes_with_an_ai_coding_daily_report(repo_copy):
    data = repo_copy / "data"
    scores = copy.deepcopy(SCORES)
    rows = scores["v3"]["planRows"]
    assert len(rows) >= 2
    # v3.14.0: rows[0] and rows[1] share one pooled route, so pick the first route used by exactly
    # one plan row (the same probe property: chosen rests on one row, other on a different row).
    from collections import Counter
    counts = Counter(row["routeId"].split("#")[0] for row in rows)
    chosen = next(row["routeId"].split("#")[0] for row in rows if counts[row["routeId"].split("#")[0]] == 1)
    other = next(row["routeId"].split("#")[0] for row in rows if row["routeId"].split("#")[0] != chosen)
    # Point exactly one plan row at the chosen route (rows[0] may originally name a pooled route).
    chosen_row = next(row for row in rows if row["routeId"].split("#")[0] == chosen)
    chosen_row["routeId"] = f"{chosen}#m1"  # a pooled member's suffix still names its route
    document = json.loads((data / "plan_cost_routes.json").read_text())
    for route in document["routes"]:
        # Strip every AI Coding Daily report first (the committed pooled routes carry one), so only the
        # synthetic chosen route counts; the mirror observer on `other` still must not count.
        reports = [report for report in route.get("independentReports") or [] if not str(report.get("observer") or "").startswith("AI Coding Daily")]
        if route["id"] == chosen:
            reports.append({"observer": "AI Coding Daily"})
        elif route["id"] == other:
            reports.append({"observer": "AI Coding Daily (mirror)"})  # another observer's name is not the source
        route["independentReports"] = reports
    (data / "plan_cost_routes.json").write_text(json.dumps(document))
    assert f.named_figures(scores, data)[f"{value_v3.q.DEFAULT_TRACK}.planAicdRows"] == "1"
    for route in document["routes"]:
        route["independentReports"] = [report for report in route["independentReports"] if not str(report.get("observer") or "").startswith("AI Coding Daily")]
    (data / "plan_cost_routes.json").write_text(json.dumps(document))
    figures = f.named_figures(scores, data)
    assert all(figures[f"{track}.planAicdRows"] == "0" for track in value_v3.q.TRACKS)


# --------------------------------------------------------------------------
# value_v3.ranking_coverage and coverage_text (O166, review M4)
# --------------------------------------------------------------------------

def test_coverage_without_a_previous_record_is_a_first_release():
    for previous in (None, {}, {"version": "v3.6.0"}):
        coverage = value_v3.ranking_coverage(6, 25, previous)
        assert coverage == {"ranked": 6, "cohort": 31, "share": 6 / 31, "previousShare": None, "flag": None,
                            "status": value_v3.NO_PREVIOUS_COVERAGE}
        assert value_v3.coverage_text(coverage) == f"ranks 6 of 31 cohort configurations; {value_v3.NO_PREVIOUS_COVERAGE}"
    assert value_v3.ranking_coverage(0, 0, None)["share"] is None


def test_coverage_on_the_same_cohort_holds_or_flags_a_drop():
    held = value_v3.ranking_coverage(6, 25, {"ranked": 5, "cohort": 31, "share": 5 / 31, "version": "v3.6.0"})
    assert (held["status"], held["flag"]) == ("held or rose", None)
    assert (held["previousRanked"], held["previousCohort"], held["previousVersion"]) == (5, 31, "v3.6.0")
    assert value_v3.coverage_text(held) == "ranks 6 of 31 cohort configurations (19%) against 5 of 31 (16%) at v3.6.0"
    dropped = value_v3.ranking_coverage(4, 27, {"ranked": 5, "cohort": 31, "share": 5 / 31, "version": "v3.6.0"})
    assert (dropped["status"], dropped["flag"]) == ("dropped", value_v3.COVERAGE_DROP_FLAG)
    assert value_v3.coverage_text(dropped) == (
        f"ranks 4 of 31 cohort configurations (13%) against 5 of 31 (16%) at v3.6.0; {value_v3.COVERAGE_DROP_FLAG}")


def test_coverage_across_a_changed_cohort_says_the_shares_differ_in_kind():
    previous = {"ranked": 10, "cohort": 45, "share": 10 / 45, "version": "v3.6.0"}
    dropped = value_v3.ranking_coverage(6, 25, previous)
    assert dropped["flag"] == value_v3.COVERAGE_DROP_FLAG
    assert dropped["status"] == ("dropped (the cohort changed from 45 to 31 configurations, so the shares are of different cohorts)")
    assert value_v3.coverage_text(dropped) == (
        "ranks 6 of 31 cohort configurations (19%) against 10 of 45 (22%) at v3.6.0; the cohort changed, so the shares are of "
        f"different cohorts; {value_v3.COVERAGE_DROP_FLAG}")
    rose = value_v3.ranking_coverage(16, 15, {"ranked": 23, "cohort": 45, "share": 23 / 45, "version": "v3.6.0"})
    assert rose["flag"] is None
    assert rose["status"] == "held or rose (the cohort changed from 45 to 31 configurations, so the shares are of different cohorts)"
    assert value_v3.coverage_text(rose) == (
        "ranks 16 of 31 cohort configurations (52%) against 23 of 45 (51%) at v3.6.0; the cohort changed, so the shares are of "
        "different cohorts")
    # A previous record without its cohort size is compared without the changed-cohort note.
    unsized = value_v3.ranking_coverage(6, 25, {"ranked": 10, "share": 10 / 45, "version": "v3.6.0"})
    assert unsized["status"] == "dropped" and unsized["previousCohort"] is None
    assert "the cohort changed" not in value_v3.coverage_text(unsized)


# --------------------------------------------------------------------------
# value_v3.build: the previous release's coverage record (review M4)
# --------------------------------------------------------------------------

class Assembled(Exception):
    pass


def documents_seen(monkeypatch, data):
    """build()'s documents as handed to assembly; assembly itself is stubbed out (it is tested elsewhere)."""

    def stop(configurations, documents, frozen, *, release_day):
        raise Assembled(documents)

    monkeypatch.setattr(value_v3, "assemble_for_release", stop)
    with pytest.raises(Assembled) as caught:
        value_v3.build([], data, release_day=value_v3.date(2026, 12, 3))
    return caught.value.args[0]


def test_build_reads_the_previous_coverage_of_the_active_ranking(repo_copy, monkeypatch):
    data = repo_copy / "data"
    record = json.loads((data / value_v3.PREVIOUS_COVERAGE_FILE).read_text())
    track = value_v3.q.TRACK
    assert documents_seen(monkeypatch, data)["previousRankingCoverage"] == {**record["tracks"][track], "version": record["version"]}


def test_build_compares_against_nothing_when_the_record_or_its_ranking_is_absent(repo_copy, monkeypatch):
    data = repo_copy / "data"
    path = data / value_v3.PREVIOUS_COVERAGE_FILE
    record = json.loads(path.read_text())
    record["tracks"].pop(value_v3.q.TRACK)
    path.write_text(json.dumps(record))
    assert "previousRankingCoverage" not in documents_seen(monkeypatch, data)
    path.unlink()
    assert "previousRankingCoverage" not in documents_seen(monkeypatch, data)


def test_report_search_text_counts_a_single_undated_cell_in_the_singular():
    v3 = {"planResearchClocks": {"threeStage": "2026-11-26", "freshnessCheck": "2026-12-03"},
          "planAllowanceCells": [{"modelId": "a", "searchedThrough": "2026-11-26"}, {"modelId": "b"}]}
    assert "(1 tabulated cell has no dated search of its own)" in emit_docs.report_search_text(v3)


def test_subset_pooled_routes_names_a_route_whose_multiple_differs_from_its_cell():
    """O223 confirmation review: a route pooling one E102 group of its cell's admitting reports shows both multiples."""

    from valuerank import draft_figures
    route = {"plan": "P", "modelIds": ["m-high", "m"], "valueMultiple": 27.93,
             "independentReports": [{"observer": "B"}, {"observer": "A"}, {"observer": "C"}]}
    cell = {"status": "passes", "plan": "P", "modelId": "M", "configurations": ["m"], "admittingObservers": ["A", "B", "C"], "multiple": 26.854}
    assert draft_figures.subset_pooled_routes([route], [cell]) == (
        "M on P: the route's 27.93× against the cell's 26.85× over all 3 admitting reports")
    # The same multiple, another plan, another model, other observers, a failing cell or no multiple: nothing to name.
    for change in ({"multiple": 27.931}, {"plan": "Q"}, {"configurations": ["x"]}, {"admittingObservers": ["A", "B"]},
                   {"status": "fails"}, {"multiple": None}):
        assert draft_figures.subset_pooled_routes([route], [{**cell, **change}]) == "none"
    assert draft_figures.subset_pooled_routes([{**route, "independentReports": []}], [cell]) == "none"
