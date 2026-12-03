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
    # O53/O54: the leading max-effort ranking has one configuration per family at its top effort.
    assert rows[0][2].startswith("[GPT-6.2 Sol (max)](https://valuerank.alolabs.dev/models/gpt-6-2-sol/)")
    assert any(row[2].startswith("[Claude Opus 5.5 (max)](https://valuerank.alolabs.dev/models/claude-opus-5-5/)") for row in ranked)
    # Every cohort configuration has an AA cost today, so no row is unranked for want of one; since the 2026-11-26 release no
    # ranked row is on a subset workload either (MiMo-V2.6-Pro left the cohort), so nothing follows the ranked rows. The O184
    # placement of a subset-workload row is rebuilt synthetically in test_readme_places_a_subset_workload_row_after_the_ranked_rows.
    # O224: the rows after them have no Plan rank: the two Gemini families have no admitted plan route, so they are ranked on
    # the API basis only and marked not ranked on Plan (never an API-cost fallback).
    assert [row[2].split("]")[0] for row in unranked] == ["[Gemini 4 Neon (xhigh)", "[Gemini 4 Carbon (high)"]  # by API rank
    assert all(row[0] == "—" and row[1].isdigit() and row[10] == "not ranked on Plan" for row in unranked)
    assert "- **no cost**: AA publishes no cost for the configuration, so it has no value score and no rank (AGENTS.md); its quality is shown." in readme
    assert readme.startswith("# ValueRank\n")
    scored = sum(1 for row in v3["rows"] if row["api"]["value"] is not None)
    assert f"**Scope:** {len(v3['rows'])} cohort configurations ({scored} with a value score)" in readme and scored == len(v3["rows"])
    assert f"**Methodology:** {v3['methodologyVersion']} · {v3['basketVersion']} · anchor version {v3['anchorVersion']}" in readme
    assert "## AA intelligence and total-cost comparison" in readme


def test_readme_places_a_subset_workload_row_after_the_ranked_rows(repo_copy, pinned_clock):
    """O184: a subset-workload row follows the main-workload ranked rows with its rank within its own workload. No current row
    is on a subset workload (MiMo-V2.6-Pro, the 2026-11-01 example, left the cohort), so GPT-6 Luna (max) is made one here."""

    def subset_row(document):
        row = next(row for row in document["v3"]["rows"] if row["id"] == "gpt-6-luna")
        for basis in ("api", "planScore"):
            row[basis].update(rank=None, rankWithinWorkload=1)
        row["api"]["rankNote"] = "O184: ranked only within its own subset workload"
        row["cost"]["subset"] = True
        for plan_row in document["v3"]["planRows"]:
            if plan_row["configurationId"] == "gpt-6-luna":
                plan_row.update(rank=None, rankWithinWorkload=1)

    edit_json(repo_copy, "scores.json", subset_row)
    assert emit(repo_copy) == 0
    rows = [cells(row) for row in table_rows((repo_copy / "README.md").read_text(), "| Plan rank | API rank | Configuration")]
    # O224: the subset-workload row keeps its own-workload Plan rank, so it precedes the rows not ranked on Plan.
    assert [row[2].split("]")[0] for row in rows] == ["[GPT-6.2 Sol (max)", "[GPT-6.1 Sol (max)", "[GPT-6.1 Terra (max)", "[Claude Opus 5.5 (max)",
                                                  "[Claude Sonnet 5.5 (max)", "[GPT-6.2 Astra (max)", "[GPT-6 Astra (max)", "[GPT-6 Luna (max)",
                                                  "[Gemini 4 Neon (xhigh)", "[Gemini 4 Carbon (high)"]
    luna = rows[7]
    assert (luna[0], luna[1]) == ("1 (own workload, O184)", "1 (own workload, O184)") and luna[10].startswith("subset cost")


def ranking_rows(text, heading=None):
    """The README ranking table rows by configuration label; ``heading`` picks the table after that heading."""

    if heading is not None:
        text = text.split(heading, 1)[1]
    return {cells(row)[2].split("](")[0].lstrip("["): cells(row) for row in table_rows(text, "| Plan rank | API rank | Configuration")}


def test_readme_flags_unranked_plan_and_subset_rows(emitted):
    readme = (emitted / "README.md").read_text()
    rows = ranking_rows(readme)
    # E37: AA marks tasks of one of Claude Opus 5.5 (max)'s basket components missing or declined.
    # O175: the Opus rows' 0.03-0.04% Index residual is within the materiality band, so no partial component.
    assert rows["Claude Opus 5.5 (max)"][10] == "route possibly superseded"
    assert rows["GPT-6 Astra (max)"][6] == "100%" and rows["GPT-6 Astra (max)"][10] == "route possibly superseded"
    # O91-O95: a route resting on a controlled measurement inside an accounting-fault window is flagged.
    assert rows["GPT-6.1 Sol (max)"][10] == "route possibly superseded, fault window"
    # O45: GPT-6.1 Sol keeps its own SemiAnalysis figure; another Claude model takes Opus 5.5's figure as an assumption.
    assert rows["GPT-6.1 Sol (max)"][9] == "ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured)"
    assert rows["Claude Sonnet 5.5 (max)"][9] == "Claude Pro $20 · common Claude assumption (58.9×, assumption)"
    # AA states its published cost for Claude Haiku 5.5 omits a pricing term (ranked in the AI Coding Daily ranking).
    aicd = ranking_rows(readme, "### AI Coding Daily ranking")
    assert aicd["Claude Haiku 5.5 (high)"][10] == "AA cost caveat, route possibly superseded"
    # O224/O17: rows without an admitted Plan route are not ranked on Plan (no Plan rank, value, cost or route; never an
    # API-cost fallback); a row scored on a subset workload is flagged subset cost. Since O222 GPT-6.2 Sol and Astra take
    # their O45 routes, so only the two Gemini families have no plan route;
    # no ranked row is on a subset workload (that case is rebuilt synthetically in
    # test_readme_marks_a_row_without_a_plan_route_and_a_subset_cost_row).
    unranked = {label for label, row in rows.items() if "not ranked on Plan" in row[10]}
    subset = {label for label, row in rows.items() if "subset cost" in row[10]}
    assert unranked == {"Gemini 4 Neon (xhigh)", "Gemini 4 Carbon (high)"}
    assert all(rows[label][0] == rows[label][3] == rows[label][8] == rows[label][9] == "—" for label in unranked)
    assert "API-cost fallback" not in readme
    assert ("Not ranked on the Plan basis (no admitted plan route, owner decision O224; every cell searched in four stages, O222): "
            "Gemini 4 Carbon (high) and Gemini 4 Neon (xhigh). They stay ranked on the API basis.") in readme
    assert rows["GPT-6.2 Sol (max)"][9] == "ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption)"
    assert subset == set()
    # O219: each configuration has one Plan row, on its most favorable plan; GPT-6 Luna (max)'s OpenCode Go route (O198, 1.5x) is
    # a disclosed alternative, and its ranked row is ChatGPT Pro 500, the plan with the largest multiple.
    plans = [cells(row) for row in table_rows(readme, "| Plan rank | Configuration | Plan | Value Multiple")]
    configurations = [row[1] for row in plans]
    assert len(configurations) == len(set(configurations)) == 8
    assert next(row for row in plans if row[1] == "GPT-6 Luna (max)")[2] == "ChatGPT Pro 500" and "OpenCode Go" not in [row[2] for row in plans]


def test_readme_marks_a_row_without_a_plan_route_and_a_subset_cost_row(repo_copy, pinned_clock):
    """O224/O17: a row without an admitted Plan route is marked not ranked on Plan and shows no route; a row scored on a
    subset workload is flagged subset cost (no current row is either, so both are set on scores.json)."""

    def unrouted_and_subset(document):
        rows = {row["id"]: row for row in document["v3"]["rows"]}
        plan = rows["gpt-6-luna"]["plan"]
        plan.update(notRanked="not ranked on the Plan basis: no eligible Plan route (O224)", costUsd=None, routeId=None, amount=None,
                    selectedIdentification=None, grade=None, flags=[], selectionReason=None)
        rows["claude-sonnet-5-5"]["cost"]["subset"] = True

    edit_json(repo_copy, "scores.json", unrouted_and_subset)
    assert emit(repo_copy) == 0
    rows = ranking_rows((repo_copy / "README.md").read_text())
    assert rows["GPT-6 Luna (max)"][9] == "—" and rows["GPT-6 Luna (max)"][10] == "not ranked on Plan"
    assert rows["Claude Sonnet 5.5 (max)"][10] == "subset cost, route possibly superseded"
    scores = {cells(row)[0].split("](")[0].lstrip("["): cells(row)
              for row in table_rows((repo_copy / "scores.md").read_text(), "| Configuration | Plan rank | Plan value")}
    assert scores["Claude Sonnet 5.5 (max)"][-1] == "subset" and scores["GPT-6 Luna (max)"][-1] == "main"
    # E166, O224: a row without a route publishes no route, amount or identification.
    assert "| GPT-6 Luna (max) | — | — | — | — |" in (repo_copy / "scores.md").read_text()


def test_readme_states_what_the_interval_outputs_support(emitted):
    readme = (emitted / "README.md").read_text()
    assert "the definite frontier (no configuration can beat it on both cost and quality" in readme
    # E190: the frontier names the configurations it cannot evaluate; since 2026-11-26 there are none (no subset-workload row,
    # intervals.api.unevaluable == []), so the sentence ends with the possible frontier. Naming them is rebuilt synthetically in
    # test_unevaluable_rows_and_subset_workload_intervals_are_printed.
    api_sentence = next(line for line in readme.splitlines() if line.startswith("- API basis, main workload"))
    assert "is GPT-6.2 Astra (max), GPT-6.2 Sol (max), GPT-6 Luna (max); the possible frontier adds none. Cheapest at or above" in api_sentence
    assert "Not evaluable" not in api_sentence
    # E192: the bars are quality levels (the O34 ladder over the 10 ranked rows at the O221 weights: 60.5, 62.4 GPT-6.1 Sol, 64.6), so
    # each output compares alternatives instead of returning the bar setter. Since O221 the like-for-like workload cross-check panel
    # has 10 rows (its floor is 8), so labels are no longer withheld under O187: GPT-6.2 Sol (max) is confirmed at two bars.
    assert "Cheapest at or above quality 62.4: GPT-6.2 Sol (max) (confirmed). (Bar comparison: compares 6 configurations that can qualify.)" in api_sentence
    assert "Cheapest at or above quality 60.5: GPT-6.2 Sol (max) (confirmed). (Bar comparison: compares 8 configurations that can qualify.)" in api_sentence
    assert "Cheapest at or above quality 64.6: not unique; possibly GPT-6.2 Astra (max), GPT-6.2 Sol (max)." in api_sentence
    assert "labels withheld" not in api_sentence
    # E196: the nominal cost weight is printed with cost's covariance allocation of value variance (costInfluence.{api,plan}.
    # commonWorkload.varianceAllocation.cost = 0.34 and 0.35 since O224: the Gemini rows' API costs no longer stretch the Plan panel).
    assert "value is a 25% cost score (nominal weight; 34% of API and 35% of Plan value variance)" in readme
    assert ("That weight is nominal: on the current panel cost accounts for 34% of the variance in API value and 35% in Plan value, "
            "because quality scores spread more than cost scores") in readme
    assert "Plan basis: interval outputs not evaluated (no row has FullCost and an identified M_W (E61/E67))." in readme
    assert "so the Plan ranking is labelled exploratory" in readme
    assert "GPT-6.2 Sol (max) leads the Plan ranking at 68.9 (owner-named transfer); GPT-6.2 Sol (max) leads the API ranking at 61.7" in readme
    # The quality rank covers every cohort row with quality evidence, a cost-less one included (its quality is shown).
    # E203: the displayed record on the headline scale, beside the interval claims (displayedCheapest.api.bars).
    assert ("- API basis, displayed record (not a claim; E203): cheapest at or above quality 62.4: GPT-6.2 Sol (max) ($1,179.81 per basket run; 6 reach it); "
            "at or above quality 60.5: GPT-6.2 Sol (max) ($1,179.81 per basket run; 8 reach it); "
            "at or above quality 64.6: GPT-6.2 Sol (max) ($1,179.81 per basket run; 4 reach it).") in readme
    # O143: cheaper same-family efforts on AA's chart that the ranking could not evaluate are named beside the displayed record.
    assert ("- API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.2 Sol (max): "
            "GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).") in readme
    assert ("- Plan basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): below GPT-6.2 Sol (max): "
            "GPT-6.2 Sol (xhigh), GPT-6.2 Sol (high), GPT-6.2 Sol (medium), GPT-6.2 Sol (low).") in readme
    # O50: the max-effort ranking admits the Coding Agent Index (v2.1: 124 of its 322 tasks are SWE-Atlas QnA), so the coding share
    # names it and its unrewarded SWE-Atlas QnA. Since O210 GDP.pdf has a quality leaf, so AA-Briefcase alone has none.
    assert ("Coding and terminal tasks (Coding Agent Index, Terminal-Bench 4.1 (AA Index run), FrontierCode 2.0) make up 58% of the basket's cost (median over 10 configurations "
            "with the full basket; 53% to 64%); with Terminal-Bench-Science's terminal tasks, whose quality O136 files under science, 74% (69% to 81%; E343); "
            "AA-Briefcase, which has no quality leaf, makes up 11%; the Coding Agent Index's SWE-Atlas QnA (124 of its 322 tasks) has no quality leaf either") in readme
    # Reviewer 79 (E299): the O145 retained rows leave the frontier-only population (10 ranked, 4 retained: GPT-6 Astra, Claude
    # Sonnet 5.5, GPT-6.1 Terra, GPT-6 Luna), leaving 6 configurations (diagnostics.frontierAnchors.bar).
    assert ("- **Frontier-families bar (E199, sensitivity; the frozen bar stays primary):** quality 64.6 over 6 configurations; cheapest at or above it on the "
            "API main workload: not unique; possibly GPT-6.2 Astra (max), GPT-6.2 Sol (max) (compares 4 configurations that can qualify).") in (emitted / "scores.md").read_text()
    assert "FrontierCode 2.0 and Terminal-Bench-Science once at API rates" in readme


def test_methodology_leaf_weights_fill_the_quality_share(emitted):
    text = (emitted / "methodology.md").read_text()
    rows = [cells(row) for row in table_rows(text, "| Leaf | Group | Weight, max-effort ranking | Weight, AI Coding Daily ranking")]
    # O53-O55: every leaf of either ranking, with a dash where a ranking does not use it; each column fills 100% of quality.
    # 12 leaves: O220 excluded GDPval-AA and AA-LCR and O221 Code Migration (no ranking uses it now); GDP.pdf takes 20/3%.
    assert len(rows) == 12
    assert any(row[0].startswith("[GDP.pdf (AA)]") and row[2:5] == ["6.67%", "6.67%", "6.67%"] for row in rows)
    for column in (2, 3, 4):
        assert sum(float(row[column].rstrip("%")) for row in rows if row[column] != "—") == pytest.approx(100.0, abs=0.05)
    assert "Value on a basis = **25%** × cost score + **75%** × quality score" in text
    cohort = text.split("## Cohort\n", 1)[1].split("\n## ", 1)[0]
    # data/scores.json models[].aaFrontierTier: since O221 the frontier families GPT-6.2 Sol and Astra are ranked at max, and the
    # near families Gemini 4 Carbon and Neon join Claude Opus 5.5 (max).
    assert "- On AA's rendered frontier (2): GPT-6.2 Astra (max), GPT-6.2 Sol (max)" in cohort
    assert "- Near-frontier family (3): Gemini 4 Carbon (high), Gemini 4 Neon (xhigh), Claude Opus 5.5 (max)" in cohort
    assert "- Plotted on or near AA's rendered frontier, another effort of a frontier or near family (O51) (1): GPT-6.1 Sol (max)" in cohort
    # O145: configurations that left the frontier and near gap at this release are kept one more release (aaFrontierTier "left cohort").
    assert ("- Left the frontier and near gap at this release, kept one more release (O145) (4): GPT-6 Astra (max), "
            "Claude Sonnet 5.5 (max), GPT-6.1 Terra (max), GPT-6 Luna (max)") in cohort
    # O36/O38: configurations still missing a benchmark after the logged search are listed with the gap, not ranked; O53 names
    # those the AI Coding Daily ranking ranks (20 listed here plus the ranked GPT-6 Luna (max), GPT-6.1 Terra (max) and Gemini 4 Neon
    # (xhigh) make its 23 rows).
    assert ("35 more cohort configurations are listed, not ranked, because a quality benchmark is still missing after an exhaustive search logged within 7 days "
            "of the cutoff (O36; a required frontier family is listed the same way, O38): GPT-6.2 Astra (high) (no Vibe Code Bench v1.1 (Vals), "
            "LiveBench 2.0 Overall); Gemini 4 Neon (high) (no Vibe Code Bench v1.1 (Vals), LiveBench 2.0 Overall);") in cohort
    assert "MiMo-V2.6-Flash (no Bug Hunt Bench, LiveBench 2.0 Overall)" in cohort
    assert "Code Migration" not in cohort and "GDPval-AA" not in cohort and "AA-LCR" not in cohort
    assert "Of these, 20 are ranked in the AI Coding Daily ranking (O53): GPT-6.2 Astra (high), Gemini 4 Neon (high), GPT-6.2 Astra (medium)," in cohort
    # The v5 cohort is the whole 45-configuration roster (10 ranked + 35 listed), so no roster model is left outside it;
    # any "remaining roster models" sentence must count none.
    remaining = re.search(r"The remaining (\d+) roster models? (?:is|are) not ranked", cohort)
    assert remaining is None or remaining.group(1) == "0"
    assert "- Claude: User authorizes (2026-10-18, Option 2)" in text


def test_scores_md_ranking_matches_scores_json(emitted):
    v3 = v3_document()
    text = (emitted / "scores.md").read_text()
    assert text.startswith(f"# ValueRank {emit_docs.VERSION} Scores")
    rows = [cells(row) for row in table_rows(text, "| Configuration | Plan rank | Plan value")]
    # O224: rows without a Plan rank follow by API rank.
    by_plan = sorted(v3["rows"], key=lambda row: (row["planScore"]["rank"] is None, row["api"]["rank"] is None, row["planScore"]["rank"] or 0, row["api"]["rank"] or 0))
    assert [row[2] for row in rows] == ["—" if row["planScore"]["value"] is None else f"{row['planScore']['value']:.2f}" for row in by_plan]
    assert [row[6] for row in rows] == [f"{row['api']['costScore']:.2f}" for row in by_plan]
    # 35 cohort rows without the max-effort ranking's set (O36, O53; v3.incompleteEvidence has 35 entries, 45 - 10 ranked); the
    # v5 cohort is the whole roster, so none is outside it (O51).
    assert len(table_rows(text, "| Model | Reasons")) == len(v3["incompleteEvidence"]) == 35
    assert "### API basis: rank 1" in text and "### Plan basis: on the frontier" in text
    # O48/O219: the Plan streams exclude transfer-dependent plan rows, each named as a configuration on its plan (one row per
    # configuration since O219: the max-effort ranking's five owner-assumption rows since O222, GPT-6.2 Sol and Astra included).
    assert ("Plan streams S1, S2, S1 endpoint-heavy, S1M, S1T and S1T recentred run with owner assumptions off (owner-named transfers, O46 provider quota ceilings "
            "and O198 published dollar limits; E167): Claude Sonnet 5.5 (max) on Claude Pro, GPT-6 Luna (max) on ChatGPT Pro 500, GPT-6.1 Terra (max) on ChatGPT Pro 500, "
            "GPT-6.2 Astra (max) on ChatGPT Pro 500, GPT-6.2 Sol (max) on ChatGPT Pro 500 depend on an owner assumption "
            "and are unevaluable there (—), never reselected or replaced by API cost.") in text
    assert "| $1,178 per month: assumed API-equivalent consumption (owner-named transfer) from claude-pro-opus55-semianalysis |" in text
    assert "| GPT-6.1 Sol (max) | ChatGPT Pro 500 $500 · GPT-6.1 Sol (10.772×, measured) | $5,386 per month: measured-workload capacity |" in text
    # Since O221 the cross-check panel has 10 rows (floor 8), so the headline bar's candidate earns its label: every kernel check met.
    assert "| quality 62.4 | GPT-6.2 Sol (max) | supported under all registered role-group kernel checks | 100.0% to 100.0% | UU met, UH met, HU met, HH met | yes |" in text


def test_scores_md_prints_a_dash_for_a_configuration_without_a_rank(repo_copy, pinned_clock):
    """AGENTS.md: a configuration without a cost has no value score and no rank; like README, scores.md prints "—"."""

    def drop_cost(document):
        row = next(row for row in document["v3"]["rows"] if row["id"] == "gpt-6-luna")
        for basis in ("api", "planScore"):
            row[basis].update(rank=None, value=None, costScore=None)
        for plan_row in document["v3"]["planRows"]:
            if plan_row["configurationId"] == "gpt-6-luna":
                plan_row.update(rank=None, value=None, costScore=None)

    edit_json(repo_copy, "scores.json", drop_cost)
    assert emit(repo_copy) == 0
    text = (repo_copy / "scores.md").read_text()
    rows = {cells(row)[0].split("](")[0].lstrip("["): cells(row) for row in table_rows(text, "| Configuration | Plan rank | Plan value")}
    no_cost = rows["GPT-6 Luna (max)"]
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
    bar["possibleCheapest"] = ["gpt-6-luna", "gpt-6.1-sol"]
    plan["bars"].append({**copy.deepcopy(bar), "status": "unresolved"})
    plan["bars"].append({**copy.deepcopy(bar), "confirmedCheapest": "gpt-6-astra"})
    # E183: an O29 blocker competes without a label of its own.
    plan["blockers"] = ["claude-sonnet-5-5"]
    plan["frontier"]["claude-sonnet-5-5"] = {"status": "no interval label: AA cost on a price not in force at V (O29); competes over its current-tariff hull"}
    bar["rows"]["claude-sonnet-5-5"] = {"status": "no interval label"}
    v3["intervals"]["plan"] = plan


def test_plan_interval_outputs_and_unconfirmed_bars_are_described(repo_copy, pinned_clock):
    edit_json(repo_copy, "scores.json", evaluated_plan_intervals)
    assert emit(repo_copy) == 0
    readme = (repo_copy / "README.md").read_text()
    plan_sentence = next(line for line in readme.splitlines() if line.startswith("- Plan basis, main workload"))
    assert "Not evaluable" not in plan_sentence
    # The headline bar is the lower-median quality, 62.4 (GPT-6.1 Sol (max)'s at the O221 weights).
    assert "Cheapest at or above quality 62.4: not unique; possibly GPT-6 Luna (max), GPT-6.1 Sol (max)." in plan_sentence
    assert "Cheapest at or above quality 62.4: unresolved." in plan_sentence
    assert "Cheapest at or above quality 62.4: GPT-6 Astra (max) (confirmed). (Bar comparison: compares 6 configurations that can qualify.)" in plan_sentence
    # Reviewer 72 (O63): the labelled rows' safety-refusal flags follow the labels (rows[].agentSafety: 966 attempts this release).
    assert "GPT-6.2 Sol (max) (25 blocked and 0 fallback attempts of 966)." in plan_sentence
    # O182: under uncertain agreement the labels are issued and carry the cross-check warning.
    assert plan_sentence.endswith("`diagnostics.workloadCrossCheck.attribution`.") and "O160, O183" in plan_sentence
    scores = (repo_copy / "scores.md").read_text()
    assert "**Plan basis, main workload: frontier.** Not evaluable: none." in scores
    assert "Status certified; confirmed cheapest: none." in scores
    assert "Status unresolved." in scores
    blocker = "Competing without a label of its own (E183): Claude Sonnet 5.5 (max): AA cost on a price not in force at V (O29); competes over its current-tariff hull."
    assert blocker in plan_sentence
    assert blocker in scores


def test_unevaluable_rows_and_subset_workload_intervals_are_printed(repo_copy, pinned_clock):
    """E190: interval outputs on a subset workload follow the main ones; unevaluable rows are named."""

    def subset_intervals(document):
        v3 = document["v3"]
        v3["intervals"]["api"]["unevaluable"] = ["claude-opus-5-5", "gpt-6-luna"]
        v3["subsetIntervals"] = {"subset": {"components": ["aa-briefcase", "gdp-pdf"], "api": copy.deepcopy(v3["intervals"]["api"]), "plan": copy.deepcopy(v3["intervals"]["plan"])}}

    edit_json(repo_copy, "scores.json", subset_intervals)
    assert emit(repo_copy) == 0
    readme = (repo_copy / "README.md").read_text()
    assert "Not evaluable on this workload: Claude Opus 5.5 (max), GPT-6 Luna (max)." in readme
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
        next(model for model in document["models"] if model["id"] == "gpt-6-luna")["rankingInclusionReasons"] = []

    edit_json(repo_copy, "scores.json", drop_reasons)
    with pytest.raises(ValueError, match="gpt-6-luna has no recorded cohort inclusion reason"):
        emit(repo_copy)


def test_terminal_bench_harness_diagnostic_reports_tau_when_defined(repo_copy, pinned_clock):
    def undefined_agreement(document):
        document["v3"]["diagnostics"]["qualityAgreement"].update(tau=None, interval=None, status="undefined (panel too small)")
        document["v3"]["diagnostics"]["groupDrift"].pop("groups")

    edit_json(repo_copy, "scores.json", undefined_agreement)
    assert emit(repo_copy) == 0
    text = (repo_copy / "scores.md").read_text()
    # The panel is the 10 ranked rows (diagnostics.qualityAgreement.panel).
    assert "- **Quality agreement:** quality agreement (matched-panel sensitivity): undefined (panel too small); panel of 10 rows." in text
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
    # The max-effort ranking has one workload now (no subset workload), so its anchor sentence appears once.
    assert section.count("Official Plan anchors are set by GPT-6.1 Sol (max) on ChatGPT Pro 500 (controlled measurement) at the low end and GPT-6 Astra (max) on ChatGPT Pro 200 (controlled measurement) at the high end.") == 1
    assert "owner-named transfer) at the" not in section and "on API-cost fallback at the" not in section
    # A frozen setter at another effort of the same model is named at its own effort (O91): the common-leaf ranking's low
    # setter and both of the AI Coding Daily ranking's setters (measuredOnlyPlanView.calibration.workloads[].officialAnchorProvenance).
    assert 'Official Plan anchors are set by GPT-6.1 Sol (low) on ChatGPT Pro 500 (same-model measurement from another effort) at the low end and GPT-6 Astra (high) on ChatGPT Pro 200 (same-model measurement from another effort) at the high end.' in section
    assert 'Official Plan anchors are set by GPT-6.1 Sol (low) on ChatGPT Pro 500 (same-model measurement from another effort) at the low end and GPT-6 Astra (max) on ChatGPT Pro 200 (controlled measurement) at the high end.' in section
    # O219 re-froze the Plan anchors over one row per configuration (a5); the calibration reads them (measuredOnlyPlanView.calibration).
    assert 'Pairwise reversals: none. Largest value change: 0.00 points.' in section
    assert 'Pairwise reversals: none. Largest value change: 0.00 points.' in section
    assert 'Pairwise reversals: none. Largest value change: 0.00 points.' in section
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
