"""End-to-end behaviour of ``emit_docs.main`` against temporary repo copies (methodology v3)."""

import copy
import json
import re
import runpy
import shutil
import sys

import pytest

from test_emit_docs_support import committed, edit_json, emit
from valuerank import emit_docs
from valuerank import paths
from valuerank import positioning
from valuerank import value_v3
from valuerank import quality as q


@pytest.fixture
def emitted(repo_copy, pinned_clock):
    assert emit(repo_copy) == 0
    return repo_copy


def v3_document():
    return json.loads(committed("data/scores.json"))["v3"]


def table_rows(text, header_prefix):
    """Rows of the markdown table whose header line starts with ``header_prefix``."""

    lines = text.splitlines()
    start = next(i for i, line in enumerate(lines) if line.startswith(header_prefix))
    rows = []
    for line in lines[start + 2:]:
        if not line.startswith("|"):
            break
        rows.append(line)
    return rows


def cells(row):
    return [cell.strip() for cell in row.strip("|").split(" | ")]


def test_readme_ranks_configurations_in_plan_order(emitted):
    v3 = v3_document()
    readme = (emitted / "README.md").read_text()
    rows = [cells(row) for row in table_rows(readme, "| Plan rank | API rank | Configuration")]
    by_plan = sorted((row for row in v3["rows"] if row["planScore"]["rank"] is not None), key=lambda row: row["planScore"]["rank"])
    ranked, unranked = rows[:len(by_plan)], rows[len(by_plan):]
    assert [int(row[0]) for row in ranked] == [row["planScore"]["rank"] for row in by_plan]
    assert [int(row[1]) for row in ranked] == [row["api"]["rank"] for row in by_plan]
    assert [row[3] for row in ranked] == [f"{row['planScore']['value']:.1f}" for row in by_plan]
    assert [row[4] for row in ranked] == [f"{row['api']['value']:.1f}" for row in by_plan]
    # O226: the leading ValueRank (common-leaf) ranking ranks every effort AA's runs share.
    assert rows[0][2].startswith("[Muse Ember 1.1 (max)](https://valuerank.alolabs.dev/models/muse-ember-1-1/)")
    # v3.14.0: Claude Opus 5.5 left the cohort; GPT-6.2 Sol (max) is the API leader among the ranked rows.
    assert any(row[2].startswith("[GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/)") for row in ranked)
    # Every cohort configuration has an AA cost today, so no row is unranked for want of one; since the 2026-11-26 release no
    # ranked row is on a subset workload either (MiMo-V2.6-Pro left the cohort), so nothing follows the ranked rows. The O184
    # placement of a subset-workload row is rebuilt synthetically in test_readme_places_a_subset_workload_row_after_the_ranked_rows.
    # O224: a row without an admitted plan route would follow them, ranked on the API basis only; Gemini 4 Carbon, the only
    # such row, left every ranking at O230 (no VulcanBench row), so none follows. O223: Gemini 4 Neon ranks on its report route.
    assert unranked == []
    assert "- **no cost**: AA publishes no cost for the configuration, so it has no value score and no rank (AGENTS.md); its quality is shown." in readme
    assert readme.startswith("# ValueRank\n")
    scored = sum(1 for row in v3["rows"] if row["api"]["value"] is not None)
    assert f"**Scope:** {len(v3['rows'])} ranked configurations ({scored} with a value score) of a {len(json.loads(committed('data/scores.json'))['models'])}-configuration AA-mapped roster" in readme and scored == len(v3["rows"])
    assert f"**Methodology:** {v3['methodologyVersion']} · {v3['basketVersion']} · anchor version {v3['anchorVersion']}" in readme
    assert "## AA intelligence and total-cost comparison" in readme


def test_readme_places_a_subset_workload_row_after_the_ranked_rows(repo_copy, pinned_clock):
    """O184: a subset-workload row follows the main-workload ranked rows with its rank within its own workload. No current row
    is on a subset workload (MiMo-V2.6-Pro, the 2026-11-01 example, left the cohort), so Claude Fable 5.2 (xhigh) is made one here
    (v3.14.0: GPT-6.1 Sol (max) is no longer ranked in any ranking)."""

    def subset_row(document):
        # O226: the Frontier Leaders (max-effort) ranking's section and table keep this example.
        section = document["v3Tracks"]["max"]
        row = next(row for row in section["rows"] if row["id"] == "claude-fable-5-2-xhigh")
        for basis in ("api", "planScore"):
            row[basis].update(rank=None, rankWithinWorkload=1)
        row["api"]["rankNote"] = "O184: ranked only within its own subset workload"
        row["cost"]["subset"] = True
        for plan_row in section["planRows"]:
            if plan_row["configurationId"] == "claude-fable-5-2-xhigh":
                plan_row.update(rank=None, rankWithinWorkload=1)

    edit_json(repo_copy, "scores.json", subset_row)
    assert emit(repo_copy) == 0
    rows = [cells(row) for row in table_rows((repo_copy / "README.md").read_text().split("### Frontier Leaders ranking", 1)[1], "| Plan rank | API rank | Configuration")]
    # O224: the subset-workload row keeps its own-workload Plan rank, so it precedes the rows not ranked on Plan.
    # v3.14.0: Muse Ember 1.1 (max) enters first on the Plan basis; the made-subset Fable (xhigh) follows the ranked rows.
    assert [row[2].split("]")[0] for row in rows] == ["[Muse Ember 1.1 (max)", "[GPT-6.2 Sol (max)", "[Gemini 4 Neon (xhigh)",
                                                  "[Claude Fable 5.2 (max)", "[Claude Fable 5.2 (xhigh)"]
    sol = rows[4]
    assert (sol[0], sol[1]) == ("1 (own workload, O184)", "1 (own workload, O184)") and sol[10].startswith("subset cost")


def ranking_rows(text, heading=None):
    """The README ranking table rows by configuration label; ``heading`` picks the table after that heading."""

    if heading is not None:
        text = text.split(heading, 1)[1]
    return {cells(row)[2].split("](")[0].lstrip("["): cells(row) for row in table_rows(text, "| Plan rank | API rank | Configuration")}


def test_readme_flags_unranked_plan_and_subset_rows(emitted):
    readme = (emitted / "README.md").read_text()
    rows = ranking_rows(readme)
    # v3.14.0: the Claude 5.5 rows left the cohort. Muse Ember 1.1 (max) carries no flag on its O234 route;
    # GPT-6 Luna (low) rests on a fault-window measurement (O91-O95) under the common GPT assumption.
    assert rows["Muse Ember 1.1 (max)"][10] == "—"
    assert rows["GPT-6 Luna (low)"][10] == "route possibly superseded, fault window"
    assert rows["GPT-6 Luna (low)"][9] == "ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption)"
    aicd = ranking_rows(readme, "### AI Coding Daily ranking")
    assert aicd["GPT-6 Luna (medium)"][9] == "ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption)"
    assert aicd["GPT-6 Luna (medium)"][10] == "route possibly superseded, fault window"
    # O224/O17: rows without an admitted Plan route are not ranked on Plan (no Plan rank, value, cost or route; never an
    # API-cost fallback); a row scored on a subset workload is flagged subset cost. Since O222 GPT-6.2 Sol and Astra take
    # their O45 routes, so only the two Gemini families have no plan route;
    # no ranked row is on a subset workload (that case is rebuilt synthetically in
    # test_readme_marks_a_row_without_a_plan_route_and_a_subset_cost_row).
    unranked = {label for label, row in rows.items() if "not ranked on Plan" in row[10]}
    subset = {label for label, row in rows.items() if "subset cost" in row[10]}
    # O230: Gemini 4 Carbon, the only ranked row without a plan route, has no VulcanBench row and left every ranking.
    assert unranked == set()
    # F5 (review ladder round 1): the O72 policy text is past tense for a model that left the cohort (O230).
    methodology_text = (emitted / "methodology.md").read_text()
    assert "Gemini 4 Carbon has no admitted route, so it is not ranked" not in methodology_text
    assert "Gemini 4 Carbon had no admitted route and was not ranked on the Plan basis (O224) until it left the cohort (O230)" in methodology_text
    assert "API-cost fallback" not in readme and "Not ranked on the Plan basis (no admitted plan route" not in readme
    # O223 (confirmation review N1, N2): Gemini 4 Neon takes its Google AI Pro report route.
    assert rows["Gemini 4 Neon (xhigh)"][9] == "Google AI Pro $19.99 · Gemini 4 Neon · end-user reports (O223, O218 precedent) (27.93×, estimate)"
    # O223: GPT-6.2 Sol takes its ChatGPT Plus report route (two pooled end-user reports, O218 precedent); GPT-6.2 Astra's
    # most favorable plan stays the O45 assumption on ChatGPT Pro 500.
    assert rows["GPT-6.2 Sol (max)"][9] == "ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate)"
    # Restores the deleted GPT-6.2 Astra (max) cell pin: Astra (max) is unranked at v3.14.0 (no Plan row), so the same route kind
    # (a ChatGPT Pro 500 common-GPT owner-named transfer, grade assumption at the 10.772x donor multiple) is pinned on every
    # present row that carries it, with the v3.14.0 README text: the three GPT-6.1 Terra rows.
    terra_cell = "ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption)"
    for effort in ("medium", "high", "xhigh"):
        assert rows[f"GPT-6.1 Terra ({effort})"][9] == terra_cell, effort
        assert rows[f"GPT-6.1 Terra ({effort})"][10] == "route possibly superseded, fault window", effort
    assert "GPT-6.2 Astra (max)" not in rows  # data fact: unranked at v3.14.0, so its old cell has no row to pin
    assert subset == set()
    # O219: each configuration has one Plan row, on its most favorable plan; GPT-6 Luna's OpenCode Go route (O198, 1.5x) is a
    # disclosed alternative, and its ranked AI Coding Daily row is ChatGPT Pro 500, the plan with the largest multiple.
    plans = [cells(row) for row in table_rows(readme, "| Plan rank | Configuration | Plan | Value Multiple")]
    configurations = [row[1] for row in plans]
    assert len(configurations) == len(set(configurations)) == 20  # v3.14.0: the ValueRank ranking's 20 Plan rows
    assert aicd["GPT-6 Luna (medium)"][9].startswith("ChatGPT Pro 500") and "OpenCode Go" not in [row[2] for row in plans]


def test_methodology_cites_each_frozen_file_with_its_own_anchor_version(emitted):
    """F2 (review ladder round 1): each frozen file is cited with its own anchorVersion, read from that file."""
    methodology = (emitted / "methodology.md").read_text()
    data = emitted / "data"
    for track in q.TRACKS:
        # The emitted copy is a repo copy without the frozen files' git history; read the committed files.
        from valuerank.paths import ROOT as _ROOT
        frozen = json.loads((_ROOT / "data" / value_v3.track_file(value_v3.FROZEN_FILE, track)).read_text())
        fname = value_v3.track_file(value_v3.FROZEN_FILE, track)
        # Same-line pairing: the file link and its own (backtick-delimited) version must
        # share one line, so a swapped pair cannot pass as separate substrings. The
        # closing backtick also pins the max version as not followed by -common/-aicd.
        lines = [line for line in methodology.splitlines() if f"[data/{fname}](data/{fname})" in line]
        assert len(lines) == 1, fname
        assert f"anchor version `{frozen['anchorVersion']}`" in lines[0], (fname, lines[0])
    assert "[data/v3_frozen.json](data/v3_frozen.json): frozen anchors, bar policy and anchor policy for anchor version `v3-2026-12-28-a15-common`" not in methodology


def test_readme_marks_a_row_without_a_plan_route_and_a_subset_cost_row(repo_copy, pinned_clock):
    """O224/O17: a row without an admitted Plan route is marked not ranked on Plan and shows no route; a row scored on a
    subset workload is flagged subset cost (no current row is either, so both are set on scores.json)."""

    def unrouted_and_subset(document):
        rows = {row["id"]: row for row in document["v3"]["rows"]}
        # v3.14.0: GPT-6.2 Astra (max) is unranked (incomplete); make GPT-6.2 Sol (max) the unrouted example
        # and Muse Ember 1.1 (max) the subset-cost example (same properties).
        plan = rows["gpt-6.2-sol"]["plan"]
        plan.update(notRanked="not ranked on the Plan basis: no eligible Plan route (O224)", costUsd=None, routeId=None, amount=None,
                    selectedIdentification=None, grade=None, flags=[], selectionReason=None)
        rows["muse-ember-1-1"]["cost"]["subset"] = True

    edit_json(repo_copy, "scores.json", unrouted_and_subset)
    assert emit(repo_copy) == 0
    rows = ranking_rows((repo_copy / "README.md").read_text())
    assert rows["GPT-6.2 Sol (max)"][9] == "—" and rows["GPT-6.2 Sol (max)"][10] == "not ranked on Plan"
    assert rows["Muse Ember 1.1 (max)"][10] == "subset cost"
    scores = {cells(row)[0].split("](")[0].lstrip("["): cells(row)
              for row in table_rows((repo_copy / "scores.md").read_text(), "| Configuration | Plan rank | Plan value")}
    assert scores["Muse Ember 1.1 (max)"][-1] == "subset" and scores["GPT-6.2 Sol (max)"][-1] == "main"
    # E166, O224: a row without a route publishes no route, amount or identification.
    assert "| GPT-6.2 Sol (max) | — | — | — | — |" in (repo_copy / "scores.md").read_text()


def test_readme_states_what_the_interval_outputs_support(emitted):
    readme = (emitted / "README.md").read_text()
    assert "the definite frontier (no configuration can beat it on both cost and quality" in readme
    # E190: the frontier names the configurations it cannot evaluate; since 2026-11-26 there are none (no subset-workload row,
    # intervals.api.unevaluable == []), so the sentence ends with the possible frontier. Naming them is rebuilt synthetically in
    # test_unevaluable_rows_and_subset_workload_intervals_are_printed.
    api_sentence = next(line for line in readme.splitlines() if line.startswith("- API basis, main workload"))
    # O226: the headline is the ValueRank (common-leaf) ranking, so the frontier spans the efforts it ranks.
    # E366: with the banded rows anchor-eligible, GPT-6 Luna (low)/(medium) join the definite frontier.
    assert ("is Gemini 4 Neon (high), Gemini 4 Neon (xhigh), GPT-6.2 Sol (max), GPT-6.2 Sol (high), GPT-6.2 Sol (xhigh), "
            "GPT-6.2 Sol (medium), Muse Ember 1.1 (max), Muse Ember 1.1 (high), Muse Ember 1.1 (xhigh), GPT-6 Luna (low), GPT-6 Luna (medium); the possible frontier adds none.") in api_sentence
    # Claude Fable 5.2 rests on a provider-claimed leaf, so it competes without a label of its own (E183).
    assert "Competing without a label of its own (E183): Claude Fable 5.2 (max):" in api_sentence
    assert "Not evaluable" not in api_sentence
    # E192: the bars are quality levels (the O34 ladder over the 20 ranked rows at v3.14.0: 48.4, 43.6, 58.8).
    assert "Cheapest at or above quality 48.4: not unique; possibly GPT-6.2 Sol (medium), Muse Ember 1.1 (max)." in api_sentence
    assert "Cheapest at or above quality 43.6: Muse Ember 1.1 (high) (confirmed)." in api_sentence
    assert "Cheapest at or above quality 58.8: GPT-6.2 Sol (max) (confirmed)." in api_sentence
    assert "labels withheld" not in api_sentence
    # E196: the nominal cost weight is printed with cost's covariance allocation of value variance; on the 20-row panel both
    # allocations are negative (dearer configurations score higher on quality).
    assert "value is a 25% cost score (nominal weight; -44% of API and -23% of Plan value variance)" in readme
    assert ("That weight is nominal: on the current panel cost's covariance allocation of value variance is -44% on the API basis and "
            "-23% on the Plan basis; a negative allocation means dearer configurations score higher on quality") in readme
    assert "Plan basis: interval outputs not evaluated (no row has FullCost and an identified M_W (E61/E67))." in readme
    assert "so the Plan ranking is labelled exploratory" in readme
    assert "Muse Ember 1.1 (max) leads the Plan ranking at 57.8; GPT-6.2 Sol (max) leads the API ranking at 51.7" in readme
    # E203: the displayed record on the headline scale, beside the interval claims (displayedCheapest.api.bars).
    assert ("- API basis, displayed record (not a claim; E203): cheapest at or above quality 48.4: Muse Ember 1.1 (max) ($46.20 per basket run; 11 reach it); "
            "at or above quality 43.6: Muse Ember 1.1 (high) ($33.15 per basket run; 16 reach it); "
            "at or above quality 58.8: GPT-6.2 Sol (max) ($615.00 per basket run; 6 reach it).") in readme
    # O143: cheaper same-family efforts are named when the ranking cannot evaluate them; at v3.13.0 every cheaper sibling
    # of a ranked row is itself evaluated or listed, so the sentence does not appear.
    assert "cheaper same-family efforts on AA's chart that this ranking could not evaluate" not in readme
    # O50: the max-effort ranking admits the Coding Agent Index (v2.1: 124 of its 322 tasks are SWE-Atlas QnA), so the coding share
    # names it and its unrewarded SWE-Atlas QnA. Since O210 GDP.pdf has a quality leaf, so AA-Briefcase alone has none.
    assert ("Coding and terminal tasks (Coding Agent Index, Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0) make up 64% of the basket's cost (median over 5 configurations "
            "with the full basket; 60% to 70%); with Terminal-Bench-Science's terminal tasks, whose quality O136 files under science, 81% (79% to 87%; E343); "
            "AA-Briefcase, which has no quality leaf, makes up 14%; the Coding Agent Index's SWE-Atlas QnA (124 of its 322 tasks) has no quality leaf either") in readme
    # E199: at v3.14.0 the Frontier Leaders frontier-families panel is its 4 frontier/near primaries among its 5 ranked rows.
    assert ("- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 63.2 over 4 configurations; cheapest at or above it on the "
            "API main workload: not unique; possibly Gemini 4 Neon (xhigh), GPT-6.2 Sol (max) (compares 2 configurations that can qualify and 2 blocker(s) that can qualify but earn no label (E315)).") in (emitted / "scores.md").read_text()
    assert "FrontierCode 2.0 and Terminal-Bench-Science once at API rates" in readme


def test_methodology_leaf_weights_fill_the_quality_share(emitted):
    text = (emitted / "methodology.md").read_text()
    rows = [cells(row) for row in table_rows(text, "| Leaf | Group | Weight, ValueRank ranking | Weight, Frontier Leaders ranking | Weight, AI Coding Daily ranking")]
    # O53-O55, O226: every leaf of any ranking, with a dash where a ranking does not use it; each column fills 100% of quality.
    # 13 leaves: O220 excluded GDPval-AA and AA-LCR, O221 Code Migration and O225 Vibe Code Bench; O230 added VulcanBench and
    # O231 Argo-Bench; GDP.pdf takes 20/3%, and 5% in the AI Coding Daily ranking (O231).
    assert len(rows) == 13
    assert any(row[0].startswith("[GDP.pdf (AA)]") and row[2:5] == ["6.67%", "6.67%", "5.00%"] for row in rows)
    assert any(row[0].startswith("[VulcanBench") and row[2:5] == ["10.00%", "10.00%", "10.00%"] for row in rows)
    assert any(row[0].startswith("[Argo-Bench") and row[2:5] == ["—", "—", "5.00%"] for row in rows)
    for column in (2, 3, 4):
        assert sum(float(row[column].rstrip("%")) for row in rows if row[column] != "—") == pytest.approx(100.0, abs=0.05)
    assert "Value on a basis = **25%** × cost score + **75%** × quality score" in text
    cohort = text.split("## Cohort\n", 1)[1].split("\n## ", 1)[0]
    # data/scores.json models[].aaFrontierTier; O226: a configuration ranked in any ranking is ranked, so the ValueRank
    # ranking's 28 rows are the cohort's ranked rows.
    assert "20 configurations are ranked:" in cohort
    assert ("- On AA's rendered frontier (4): GPT-6.2 Sol (xhigh), Muse Ember 1.1 (max), GPT-6.1 Terra (high), GPT-6 Luna (medium)") in cohort
    assert "- Near-frontier family (2): Gemini 4 Neon (xhigh), Claude Fable 5.2 (max)" in cohort
    assert "- Plotted on or near AA's rendered frontier, another effort of a frontier or near family (O51) (8): GPT-6.2 Sol (max)," in cohort
    assert "- Left the frontier and near gap at this release, kept one more release (O145) (6): Gemini 4 Neon (high), Claude Fable 5.2 (xhigh), Gemini 4 Neon (medium), Claude Fable 5.2 (high), GPT-6.1 Terra (xhigh), GPT-6 Luna (high)" in cohort
    # O36/O38: configurations still missing a benchmark after the logged search are listed with the gap, not ranked.
    assert ("21 more cohort configurations are listed, not ranked, because a quality benchmark is still missing after an exhaustive search logged within 7 days "
            "of the cutoff (O36; a required frontier family is listed the same way, O38): Claude Opus 5.6 (high) (no VulcanBench Frontier v4 (archived)); "
            "Claude Opus 5.6 (low) (no VulcanBench Frontier v4 (archived)); Claude Opus 5.6 (max) (no VulcanBench Frontier v4 (archived)); Claude Opus 5.6 (medium) (no VulcanBench Frontier v4 (archived)); Claude Opus 5.6 (xhigh) (no VulcanBench Frontier v4 (archived)); Claude Sonnet 5.6 (high) (no VulcanBench Frontier v4 (archived)); Claude Sonnet 5.6 (low) (no VulcanBench Frontier v4 (archived)); Claude Sonnet 5.6 (max) (no VulcanBench Frontier v4 (archived)); Claude Sonnet 5.6 (medium) (no VulcanBench Frontier v4 (archived)); GPT-6.1 Sol (no GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics); GPT-6.2 Astra (high) (no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics); GPT-6.2 Astra (max) (no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics); GPT-6.2 Astra (medium) (no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics); GPT-6.2 Astra (xhigh) (no Terminal-Bench 4.1 (AA run), GDP.pdf (AA), AutomationBench-AA, AA-Omniscience v1.1, HLE-Diamond, Terminal-Bench-Science 0.1, FrontierPhysics); GPT-6.3 Astra (high) (no VulcanBench Frontier v4 (archived)); GPT-6.3 Astra (low) (no VulcanBench Frontier v4 (archived)); GPT-6.3 Astra (max) (no VulcanBench Frontier v4 (archived)); GPT-6.3 Astra (medium) (no VulcanBench Frontier v4 (archived)); GPT-6.3 Astra (persistent) (no Bug Hunt Bench, VulcanBench Frontier v4 (archived)); GPT-6.3 Astra (xhigh) (no VulcanBench Frontier v4 (archived)); Tencent Hy4 Flash (no Bug Hunt Bench, VulcanBench Frontier v4 (archived)).") in cohort
    assert "MiMo-V2.6-Flash" not in cohort
    assert "Code Migration" not in cohort and "Vibe Code" not in cohort and "GDPval-AA" not in cohort and "AA-LCR" not in cohort
    # The cohort is the whole 41-configuration roster (20 ranked + 21 listed, v3.14.0), so no roster model is left outside it;
    # any "remaining roster models" sentence must count none.
    remaining = re.search(r"The remaining (\d+) roster models? (?:is|are) not ranked", cohort)
    assert remaining is None or remaining.group(1) == "0"
    assert "- Claude: Owner decision O235 (2026-12-17, Shafqat:" in text  # O235 replaced the O40 wording (its history is kept inside the sentence)
    assert "O40 (2026-10-18, Option 2) first applied Opus 5.5's SemiAnalysis multiples" in text


def test_scores_md_ranking_matches_scores_json(emitted):
    v3 = v3_document()
    text = (emitted / "scores.md").read_text()
    assert text.startswith(f"# ValueRank {emit_docs.VERSION} Scores")
    rows = [cells(row) for row in table_rows(text, "| Configuration | Plan rank | Plan value")]
    # O224: rows without a Plan rank follow by API rank.
    by_plan = sorted(v3["rows"], key=lambda row: (row["planScore"]["rank"] is None, row["api"]["rank"] is None, row["planScore"]["rank"] or 0, row["api"]["rank"] or 0))
    assert [row[2] for row in rows] == ["—" if row["planScore"]["value"] is None else f"{row['planScore']['value']:.2f}" for row in by_plan]
    assert [row[6] for row in rows] == [f"{row['api']['costScore']:.2f}" for row in by_plan]
    # 21 cohort rows without the ValueRank ranking's set (O36, v3.14.0; v3.incompleteEvidence has 21 entries, 41 - 20 ranked);
    # the cohort is the whole roster, so none is outside it (O51).
    assert len(table_rows(text, "| Model | Reasons")) == len(v3["incompleteEvidence"]) == 21
    assert "### API basis: rank 1" in text and "### Plan basis: on the frontier" in text
    # O48/O219: the Plan streams exclude transfer-dependent plan rows, each named as a configuration on its plan (one row per
    # configuration since O219). O223: GPT-6.2 Sol takes its ChatGPT Plus report route, so GPT-6.2 Astra (max) rests on
    # an owner assumption in the max-effort ranking, with Claude Fable 5.2 (xhigh) on Claude Max 5x since O225.
    assert ("Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings "
            "and O198 published dollar limits; E167): Claude Fable 5.2 (high) on Claude Max 20x, Claude Fable 5.2 (max) on Claude Max 20x, Claude Fable 5.2 (xhigh) on Claude Max 20x, GPT-6 Luna (high) on ChatGPT Pro 500, GPT-6 Luna (low) on ChatGPT Pro 500, GPT-6 Luna (medium) on ChatGPT Pro 500, GPT-6.1 Terra (high) on ChatGPT Pro 500, GPT-6.1 Terra (medium) on ChatGPT Pro 500, GPT-6.1 Terra (xhigh) on ChatGPT Pro 500, Muse Ember 1.1 (high) on Muse Code Power, Muse Ember 1.1 (xhigh) on Muse Code Power depend on an owner assumption "
            "and are unevaluable there (—), never reselected or replaced by API cost.") in text
    assert "| $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis |" in text
    assert "| GPT-6.1 Terra (high) | ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption) | $5,386 per month: assumed API-equivalent consumption (owner-named transfer) from chatgpt-pro500-gpt61sol-semianalysis |" in text
    assert "| GPT-6.2 Sol (max) | ChatGPT Plus $20 · GPT-6.2 Sol · two end-user reports (O223, O218 precedent) (11.72×, estimate) | $234 per month: observed eligible consumption (capacity not established) |" in text
    # v3.14.0: the Frontier Leaders panel is 5 rows; its headline bar (58.8) is the supported row below.
    assert "| quality 58.8 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks |" in text


def test_scores_md_prints_a_dash_for_a_configuration_without_a_rank(repo_copy, pinned_clock):
    """AGENTS.md: a configuration without a cost has no value score and no rank; like README, scores.md prints "—"."""

    def drop_cost(document):
        # v3.14.0: GPT-6.1 Sol (max) is unranked; GPT-6.2 Sol (max) takes the probe (same properties).
        row = next(row for row in document["v3"]["rows"] if row["id"] == "gpt-6.2-sol")
        for basis in ("api", "planScore"):
            row[basis].update(rank=None, value=None, costScore=None)
        for plan_row in document["v3"]["planRows"]:
            if plan_row["configurationId"] == "gpt-6.2-sol":
                plan_row.update(rank=None, value=None, costScore=None)

    edit_json(repo_copy, "scores.json", drop_cost)
    assert emit(repo_copy) == 0
    text = (repo_copy / "scores.md").read_text()
    rows = {cells(row)[0].split("](")[0].lstrip("["): cells(row) for row in table_rows(text, "| Configuration | Plan rank | Plan value")}
    no_cost = rows["GPT-6.2 Sol (max)"]
    assert no_cost[1] == "—" and no_cost[4] == "—", no_cost


def test_raw_data_lists_every_deepswe_configuration_and_bundle_artifact(emitted):
    configs = json.loads(committed("data/aa_deepswe.json"))["configurations"]
    text = (emitted / "raw-data.md").read_text()
    rows = table_rows(text, "| # | Agent | Evaluated model variant")
    assert len(rows) == len(configs)
    for row, config in zip(rows, configs):
        assert row.startswith(f"| {config['sourceOrder']} | {config['agent']} | {config['model']} |")
    assert f"The AA chart published {len(configs)} DeepSWE v1.1" in text
    bundle = v3_document()["evidenceBundle"]
    assert len(table_rows(text, "| Key | Artifact | SHA-256")) == len(bundle["artifacts"])
    assert bundle["artifacts"][0]["sha256"] in text


def test_readme_files_section_points_at_the_generated_site_pages(emitted):
    files = (emitted / "README.md").read_text().split("\n## Files\n", 1)[1]
    assert "- [https://valuerank.alolabs.dev/](https://valuerank.alolabs.dev/): website, generated by `valuerank.site.build` (source under [valuerank/site/](valuerank/site/))" in files
    assert "- [https://valuerank.alolabs.dev/benchmarks/terminal-bench-4/](https://valuerank.alolabs.dev/benchmarks/terminal-bench-4/): current Terminal-Bench 4.1 score-versus-cost page" in files
    assert "- [data/](data/)" in files and "- [docs/](docs/README.md)" in files


def test_summary_json_lists_only_the_markdown_outputs(repo_copy, pinned_clock, capsys):
    emit(repo_copy)
    out = capsys.readouterr().out
    summary = json.loads(out[out.rindex('{\n  "version"'):])
    assert summary["version"] == emit_docs.VERSION
    assert summary["methodology"] == v3_document()["methodologyVersion"]
    assert summary["outputs"] == ["README.md", "methodology.md", "scores.md", "raw-data.md"]


def test_emitting_without_a_site_directory_succeeds_and_creates_none(repo_copy, pinned_clock):
    shutil.rmtree(repo_copy / "site")
    assert emit(repo_copy) == 0
    assert not (repo_copy / "site").exists()


def test_main_guard_runs_the_emitter(repo_copy, pinned_clock, monkeypatch, capsys):
    monkeypatch.setattr(paths, "ROOT", repo_copy)
    monkeypatch.setattr(paths, "DATA", repo_copy / "data")
    monkeypatch.delitem(sys.modules, "valuerank.emit_docs")
    with pytest.raises(SystemExit) as exit_info:
        runpy.run_module("valuerank.emit_docs", run_name="__main__", alter_sys=True)
    assert exit_info.value.code == 0
    assert (repo_copy / "README.md").read_text() == committed("README.md")
    assert f'"version": "{emit_docs.VERSION}"' in capsys.readouterr().out


# --- branches the committed snapshot does not reach ---------------------------------------------


def test_stale_scenarios_publish_no_shares(repo_copy, pinned_clock):
    edit_json(repo_copy, "scores.json", lambda doc: doc["v3"].__setitem__("scenarios", {"status": "stale (inputs changed since the scenario run)"}))
    assert emit(repo_copy) == 0
    assert "Scenario outputs are stale (inputs changed since the scenario run); no shares are published" in (repo_copy / "scores.md").read_text()
    assert "(scenario outputs stale (inputs changed since the scenario run))" in (repo_copy / "methodology.md").read_text()


def test_no_bar_label_candidates_leave_out_the_label_table(repo_copy, pinned_clock):
    def no_labels(doc):
        for section in (doc["v3"], *doc["v3Tracks"].values()):
            section["scenarios"]["barLabels"] = []

    edit_json(repo_copy, "scores.json", no_labels)
    assert emit(repo_copy) == 0
    assert "Cheapest-above-the-bar labels" not in (repo_copy / "scores.md").read_text()


def evaluated_plan_intervals(document):
    v3 = document["v3"]
    plan = copy.deepcopy(v3["intervals"]["api"])
    plan["unevaluable"] = []
    bar = plan["bars"][0]
    # Since 2026-11-26 every committed bar is withheld under O187 (cross-check panel of 5 < 8 rows), so the evaluated
    # (certified) outcomes are set here; O182: the uncertain cross-check agreement that makes labels carry the warning is
    # likewise set, because the committed check is undefined (panel too small).
    bar["status"] = "certified"
    v3["diagnostics"]["workloadCrossCheck"].update(tau=0.4, interval=[0.0, 0.8], status="defined", warning="uncertain agreement")
    bar["confirmedCheapest"] = None
    bar["possibleCheapest"] = ["gpt-6.2-astra", "gpt-6.2-sol"]  # v3.14.0: GPT-6.1 Sol (max) left the ranked set
    plan["bars"].append(copy.deepcopy(bar))
    plan["bars"][1]["status"] = "unresolved"
    plan["bars"].append({**copy.deepcopy(bar), "confirmedCheapest": "gemini-4-neon"})
    # Every bar in the synthetic plan carries the 57.6 reference the assertions name.
    for synthetic in plan["bars"]:
        synthetic["reference"] = {**synthetic["reference"], "level": 57.6}
    # E183: an O29 blocker competes without a label of its own. (O230: Gemini 4 Carbon, the old example, is no longer ranked.)
    plan["blockers"] = ["gemini-4-neon-medium"]
    plan["frontier"]["gemini-4-neon-medium"] = {"status": "no interval label: AA cost on a price not in force at V (O29); competes over its current-tariff hull"}
    bar["rows"]["gemini-4-neon-medium"] = {"status": "no interval label"}
    v3["intervals"]["plan"] = plan
    plan["bars"][0]["reference"] = {**plan["bars"][0]["reference"], "level": 57.6}


def test_plan_interval_outputs_and_unconfirmed_bars_are_described(repo_copy, pinned_clock):
    edit_json(repo_copy, "scores.json", evaluated_plan_intervals)
    assert emit(repo_copy) == 0
    readme = (repo_copy / "README.md").read_text()
    plan_sentence = next(line for line in readme.splitlines() if line.startswith("- Plan basis, main workload"))
    assert "Not evaluable" not in plan_sentence
    # The bars are set to quality 57.6 here; its committed outcomes are replaced here by evaluated ones.
    assert "Cheapest at or above quality 57.6: not unique; possibly GPT-6.2 Astra (max), GPT-6.2 Sol (max)." in plan_sentence
    assert "Cheapest at or above quality 57.6: unresolved." in plan_sentence
    assert "Cheapest at or above quality 57.6: Gemini 4 Neon (xhigh) (confirmed)." in plan_sentence
    # Reviewer 72 (O63): the labelled rows' safety-refusal flags follow the labels (rows[].agentSafety: 966 attempts this release).
    assert "GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966);" in plan_sentence
    assert "GPT-6.2 Sol (xhigh) (22 blocked and 0 fallback attempts of 966)." in plan_sentence  # O226: the last labelled row named
    # O182: under uncertain agreement the labels are issued and carry the cross-check warning.
    assert plan_sentence.endswith("`diagnostics.workloadCrossCheck.attribution`.") and "O160, O183" in plan_sentence
    scores = (repo_copy / "scores.md").read_text()
    assert "**Plan basis, main workload: frontier.** Not evaluable: none." in scores
    assert "Status certified; confirmed cheapest: none." in scores
    assert "Status unresolved." in scores
    blocker = "Competing without a label of its own (E183): Gemini 4 Neon (medium): AA cost on a price not in force at V (O29); competes over its current-tariff hull."
    assert blocker in plan_sentence
    assert blocker in scores


def test_unevaluable_rows_and_subset_workload_intervals_are_printed(repo_copy, pinned_clock):
    """E190: interval outputs on a subset workload follow the main ones; unevaluable rows are named."""

    def subset_intervals(document):
        v3 = document["v3"]
        v3["intervals"]["api"]["unevaluable"] = ["gemini-4-neon", "gpt-6.2-sol"]  # v3.14.0 ranked subjects, same property
        v3["subsetIntervals"] = {"subset": {"components": ["aa-briefcase", "gdp-pdf"], "api": copy.deepcopy(v3["intervals"]["api"]), "plan": copy.deepcopy(v3["intervals"]["plan"])}}

    edit_json(repo_copy, "scores.json", subset_intervals)
    assert emit(repo_copy) == 0
    readme = (repo_copy / "README.md").read_text()
    assert "Not evaluable on this workload: Gemini 4 Neon (xhigh), GPT-6.2 Sol (max)." in readme
    assert "subset workload (AA-Briefcase, GDP.pdf; orderings across workloads not identified)" in (repo_copy / "scores.md").read_text()


def test_an_undefined_variance_allocation_prints_only_the_nominal_weight(repo_copy, pinned_clock):
    edit_json(repo_copy, "scores.json", lambda doc: doc["v3"]["costInfluence"]["plan"]["commonWorkload"].__setitem__("varianceAllocation", None))
    assert emit(repo_copy) == 0
    readme = (repo_copy / "README.md").read_text()
    assert "value is a 25% cost score (nominal weight) plus 75% quality" in readme and "That weight is nominal" not in readme


def test_a_ranked_row_without_route_pairs_has_no_alternatives_row(repo_copy, pinned_clock):
    """E171/E179: a ranked row with no admissible route-measurement pair is left out of the route-alternatives table."""

    def drop_pairs(doc):
        row = next(item for item in doc["v3"]["rows"] if item["plan"]["routeAlternatives"]["pairs"])
        row["plan"]["routeAlternatives"]["pairs"] = []

    assert emit(repo_copy) == 0
    before = (repo_copy / "scores.md").read_text()
    edit_json(repo_copy, "scores.json", drop_pairs)
    assert emit(repo_copy) == 0
    assert (repo_copy / "scores.md").read_text() != before


def test_policy_applications_are_printed_only_when_recorded(repo_copy, pinned_clock):
    edit_json(repo_copy, "plan_cost_routes.json", lambda doc: doc["evidencePolicy"].pop("mimoApplication"))
    assert emit(repo_copy) == 0
    text = (repo_copy / "methodology.md").read_text()
    assert "- MiMo:" not in text and "- GPT: User authorizes" in text


def test_a_ranked_row_without_an_inclusion_reason_is_refused(repo_copy, pinned_clock):
    def drop_reasons(document):
        next(model for model in document["models"] if model["id"] == "gpt-6.2-sol")["rankingInclusionReasons"] = []

    edit_json(repo_copy, "scores.json", drop_reasons)
    with pytest.raises(ValueError, match="gpt-6.2-sol has no recorded cohort inclusion reason"):
        emit(repo_copy)


def test_terminal_bench_harness_diagnostic_reports_tau_when_defined(repo_copy, pinned_clock):
    def undefined_agreement(document):
        document["v3"]["diagnostics"]["qualityAgreement"].update(tau=None, interval=None, status="undefined (panel too small)")
        document["v3"]["diagnostics"]["groupDrift"].pop("groups")

    edit_json(repo_copy, "scores.json", undefined_agreement)
    assert emit(repo_copy) == 0
    text = (repo_copy / "scores.md").read_text()
    # The panel is the ValueRank ranking's ranked rows since O226, 20 at v3.14.0 (diagnostics.qualityAgreement.panel).
    assert "- **Quality agreement:** quality agreement (matched-panel sensitivity): undefined (panel too small); panel of 20 rows." in text
    assert re.search(r"- \*\*Group drift:\*\* estimated\.\n", text)


def test_calibration_without_official_anchors_or_values_says_so(repo_copy, pinned_clock):
    def no_calibration(document):
        # O90: the AI Coding Daily ranking now has measured references too, so both rankings lose their calibration here.
        for section in [document["v3"], *document.get("v3Tracks", {}).values()]:
            calibration = section["measuredOnlyPlanView"]["calibration"]
            for item in calibration["workloads"].values():
                item["officialAnchorProvenance"] = None
                item["status"] = "measured-evidence calibration unavailable (fewer than two measured references)"
            calibration.update(status="measured-evidence calibration unavailable", values={}, reversals=[], maxAbsValueChange=None)

    edit_json(repo_copy, "scores.json", no_calibration)
    assert emit(repo_copy) == 0
    text = (repo_copy / "scores.md").read_text()
    section = text.split("#### Measured-evidence calibration (diagnostic)", 1)[1].split("## Interval outputs", 1)[0]
    assert "Status: measured-evidence calibration unavailable." in section
    # Each of the three rankings' calibrations has one workload: since 2026-11-26 the max-effort ranking has no subset workload
    # (MiMo-V2.6-Pro left the cohort), and the AI Coding Daily and O121 diagnostic rankings have measured references (O90).
    assert section.count("The workload has no official Plan anchors.") == 3
    assert "Value on measured anchors" not in section and "Pairwise reversals" not in section


def test_calibration_reports_reversals_and_the_official_anchor_extremes(emitted):
    section = (emitted / "scores.md").read_text().split("#### Measured-evidence calibration (diagnostic)", 1)[1].split("## Interval outputs", 1)[0]
    # O157: the Plan anchors are measured plan rows only, so no owner assumption or API-cost fallback sets them; the
    # setter's label names its measurement.
    # v3.14.0 (a15): Gemini 4 Neon (xhigh)'s pooled report route sets the high end in the max and common
    # rankings; in AI Coding Daily, Gemini 4 Neon (high) sets it (O231). Every setter is measured.
    assert section.count("Official Plan anchors are set by Muse Ember 1.1 (max) on Muse Code Power (concordant reports) at the low end and Gemini 4 Neon (xhigh) on Google AI Pro (concordant reports) at the high end.") == 2
    assert "owner-named transfer) at the" not in section and "on API-cost fallback at the" not in section
    assert section.count("Official Plan anchors are set by GPT-6.2 Sol (low) on ChatGPT Plus (concordant reports) at the low end and Gemini 4 Neon (high) on Google AI Pro (concordant reports) at the high end.") == 1
    assert not any("same-model measurement from another effort" in line for line in section.splitlines() if "Official Plan anchors are set by" in line)
    # v3.14.0: measured anchors equal official anchors in every ranking, so no ranking reports a reversal.
    assert section.count("Pairwise reversals: none. Largest value change: 0.00 points.") == 3
    methodology = (emitted / "methodology.md").read_text()
    assert "labelled conventional CI-range sensitivity (endpoint-conditioned; no tail model) under its interpretation contract (E165" in methodology


def test_release_text_lint_blocks_a_sentence_that_puts_run_ranges_into_scenario_shares(repo_copy, pinned_clock):
    edit_json(repo_copy, "scores.json", lambda doc: doc["v3"]["scenarios"].__setitem__("notQuantified", ["benchmark run-to-run ranges enter the S2 scenario shares"]))
    with pytest.raises(ValueError, match=r"release-text lint \(E155\) rejects: methodology.md: - benchmark run-to-run ranges enter the S2 scenario shares"):
        emit(repo_copy)


def test_a_basis_without_blockers_names_none(repo_copy, pinned_clock):
    """I79: the blocker sentence appears only when some row competes without a label."""

    def no_blockers(document):
        for section in [document["v3"], *document["v3Tracks"].values()]:
            api = section["intervals"]["api"]
            for row_id in api.get("blockers", []):
                api["frontier"].pop(row_id, None)
                for bar in api.get("bars", []):
                    bar.get("rows", {}).pop(row_id, None)
            api["blockers"] = []

    edit_json(repo_copy, "scores.json", no_blockers)
    assert emit(repo_copy) == 0
    readme = (repo_copy / "README.md").read_text()
    api_sentence = next(line for line in readme.splitlines() if line.startswith("- API basis, main workload"))
    assert "Competing without a label" not in api_sentence
    assert "**API basis, main workload: frontier.** Not evaluable:" in (repo_copy / "scores.md").read_text()


# --- landscape handoff (research/2026-10-17): positioning, plan-basis caveats, allowance evidence by measurer ---


def test_readme_and_methodology_state_the_narrow_claim_with_its_conflict_of_interest(emitted):
    readme = (emitted / "README.md").read_text()
    methodology = (emitted / "methodology.md").read_text()
    for text in (readme, methodology):
        assert positioning.CLAIM in text and positioning.CONFLICT_OF_INTEREST in text
        assert "**How ValueRank differs.**" in text
        for neighbour in positioning.NEIGHBOURS:
            assert neighbour["sites"] in text
    assert "## What ValueRank claims" in readme
    assert readme.index("## What ValueRank claims") < readme.index("## Current result")
    objective = methodology.split("## Objective and claim scope", 1)[1].split("\n## ", 1)[0]
    assert positioning.CLAIM in objective
    assert "## Upstream data licensing" in methodology and positioning.LICENSING_STATUS in methodology


def test_plan_basis_caveats_and_allowance_ranges_are_published(emitted):
    readme = (emitted / "README.md").read_text()
    methodology = (emitted / "methodology.md").read_text()
    scores = json.loads(committed("data/scores.json"))
    note = positioning.aa_dependence_note(scores["frontierSelection"]["indexVersion"], scores["frontierSelection"]["capturedAt"][:10])
    # F1 (review ladder round 1): counts are derived from the leading ranking's leaf list, not a stale literal.
    leading = q.TRACKS[q.DEFAULT_TRACK]
    aa_leaves = sum(1 for leaf in leading if leaf.source == "aa")
    assert (aa_leaves, len(leading)) == (8, 10)  # O220, O226, O230
    assert "8 of the ValueRank ranking's 10 quality leaves" in note
    assert "v5.1.1" in note and f"{aa_leaves} of the ValueRank ranking's {len(leading)} quality leaves" in note and "2026-12-26" in note
    for text in (readme, methodology):
        assert positioning.PLAN_UNIT_CLAIM in text and positioning.FAILURE_RATE_CAVEAT in text and note in text
    assert positioning.MAXIMUM_RULE in methodology
    measurements = json.loads(committed("data/plan_allowance_measurements.json"))["plans"]
    assert "### Allowance measurements by measurer" in readme
    rows = table_rows(readme, "| Plan | Measurer |")
    assert len(rows) == sum(len(plan["measurements"]) for plan in measurements)
    assert rows[0].startswith("| Claude Max 20x | Wokey | Controlled account measurement (research source grade C2) | about $1,751 per week | $1,751 | 35.0× | 2026-10-05 to 2026-10-12 |")
    # O235: plus Wokey's 2026-12-14 median (middle half $1,779-2,098) and the owner's sourcevo reading ($1,630-1,860), dated 2026-12-17.
    assert any(row.startswith("| Claude Max 20x | Wokey (gateway medians, 2026-12-14 update) | Controlled account measurement | $1,974 a week (middle half $1,779-$2,098)") for row in rows)
    assert any(row.startswith("| Claude Pro | Wokey (gateway medians, 2026-12-14 update) |") for row in rows) and any(row.startswith("| Claude Max 5x | ValueRank owner") for row in rows)
    assert ("- Claude Max 20x: $1,630 to $2,930 per week (35.0× to 58.6× the $200 fee) across 5 measurers, 2026-09-25 to 2026-12-17; 1 further figure is listed but not in the range "
            "(past ValueRank's 90-day evidence expiry and 30-day grace). The four earlier figures were measured before Anthropic's 2026-10-30 change to Max 20x") in readme
    assert "- Claude Pro: $193 to $213 per week (41.8× to 46.1× the $20 fee) from 1 measurer, 2026-12-14. ValueRank prices" in readme
    assert "owner-admitted, priced on the plan: Claude Max $100 · Wokey gateway median (10 accounts, week 11-30 to 12-07), corroborated by owner measurement (O235) at 34.02×" in readme
    assert "measured on the exact model: Claude Max $200 · Opus 5.5 at 58.63×" in readme
    assert readme.index("### Allowance measurements by measurer") > readme.index("- **fault window**")
    assert "- ChatGPT Pro 200: $480 to $670 per week (10.4× to 13.4× the $200 fee) across 2 measurers, 2026-10-04 to 2026-10-06; 2 further figures are listed but not in the range (measured before the September 29 allocation change)" in readme
    assert readme.count("No ranked Plan row is priced on this plan") == 3  # v3.14.0: Claude Pro, Claude Max 5x and ChatGPT Pro 200 price no ranked row
