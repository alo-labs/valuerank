# Verifier: O209 confirmation round 4 fixes (r249, triage T-CONFIRM3-r249)

HEAD 7ab77707, branch claude/project-thread-tepg88; all fixes uncommitted.
`subagent-model-scores.csv` ignored as instructed. Src path below =
`research/2026-10-19-methodology-codesign/draft-r249.src.md`.

## Check 1 — accepted items vs triage Minimal fixes; nothing else in src — PASS

`git diff HEAD` on the src changes exactly 10 lines (55, 80, 83, 89, 108, 114,
116, 148, 162, 179); line count 184 both sides; no other src line differs.

- **L1 (Medium)**: src:114 reads verbatim "and S1T reads one source-supported
  uncertainty, VulcanBench's published per-row standard error (O230; Vals' for
  Vibe Code Bench was the other until O225, E236); the other leaves use
  task-count approximations". src:108 inserts "VulcanBench from a normal with
  its published per-row standard error (O230), Argo-Bench with n equal to its
  task count, its mean task score read as a binomial share (an assumption,
  O231)," immediately before "and AI Coding Daily with n = 8" — deviation (b),
  see below. src:89 reads "and had no source-supported standard error until
  O230 added VulcanBench." PASS.
- **L2**: src:148 reads "to every agent-run leaf the branch registers (Bug Hunt
  and a Terminal-Bench gap fill; AI Coding Daily and VulcanBench, also run in
  agents, are not stressed)" and "transfers to Bug Hunt" (AI Coding Daily
  removed); src:179 reads "Bug Hunt, AI Coding Daily, VulcanBench and a
  tbench.ai gap fill measure". Verbatim. No code/rule change anywhere
  (`git diff HEAD --name-only` shows no `valuerank/` change), so the
  rule-question flag was not acted on, as instructed. PASS.
- **L3**: src:162 reads "(Bug Hunt and VulcanBench in the ValueRank ranking,
  with LiveBench 2.0 Overall in the max-effort ranking, and with AI Coding
  Daily and Argo-Bench in the AI Coding Daily ranking;". Verbatim. PASS.
- **L4**: src:162 reads "(LiveBench 2.0, AI Coding Daily, VulcanBench,
  Argo-Bench, the Bug Hunt scoreboard". Verbatim. PASS.
- **L5**: src:116 reads "(Bug Hunt Bench and VulcanBench; LiveBench 2.0
  Overall in the max-effort ranking; AI Coding Daily and Argo-Bench in the AI
  Coding Daily ranking)". Verbatim. PASS.
- **L6**: src:80 reads "with every column as published (last update before the
  archive 2026-11-24; rows were added on request until the board's own date of
  {{fig:source.vulcanBench.updated}})". src:83 reads "the board (v1.4.3; data
  of 2026-12-22 at this capture)" — deviation (a), see below. PASS.
- **L7**: src:55 reads "is logged with one of the two marks and does not move
  the cutoff" and "; `targetedCells` marks a search of named model and plan
  cells". Verbatim. PASS.

Ruled deviations, judged:

- **(a) src:83 literal "data of 2026-12-22 at this capture"**: preserves the
  triaged meaning exactly. The rendered text is identical to what the pinned
  marker renders today (`data/figures.json` `source.argoBench.updated` =
  2026-12-22, verified in check 3), and the date is factually correct.
- **(b) src:108 "Argo-Bench with n equal to its task count"**: preserves the
  triaged meaning. "Its task count" refers to Argo-Bench, named in the same
  clause; the count 210 is stated in the Argo-Bench row at src:83 ("TextQL's
  210 enterprise data-science and analytics tasks") and in the data (check 3).

## Check 2 — E380 passage unchanged — PASS

Src line 63 (containing "Valuation-outside rows (E380, 2026-12-27 … pending
owner ratification …)" through "**Listed rows beyond the anchors (O58)**") is
byte-identical HEAD vs worktree (passage E380→O58: 1888 chars, equal), and
src:184 (revision history, second E380 pending mark) is identical. Neither
line is among the 10 changed lines.

## Check 3 — facts vs data/code — PASS

- `data/swe_tracks.json` `sources.vulcanBench`: `updated` 2026-12-15,
  `sampling.kind` publishedStandardError (23 tasks); all 25 vulcanBench
  records carry a non-null `stderr`. `sources.argoBench`: benchmark
  "Argo-Bench v1.4.3", `updated` 2026-12-22, `sampling` tasks 210, "mean task
  score read as a binomial share, an assumption". Supports L1 src:108/114 and
  L6 src:80/83 (rendered 2026-12-15 / 2026-12-22).
- `valuerank/value_v3.py:4097-4098` `sampling_sd` returns `source["stderr"]`
  when present; `:4138` `binomial_leaf` requires `stderr is None`; `:4141-4151`
  `sampling_kernel` draws non-binomial leaves from a normal with that SD.
  `SAMPLING_TASKS` (`:105`) `"vulcanBench": 23, "argoBench": 210`. So
  VulcanBench → normal with published per-row SE, Argo-Bench (no stderr) →
  binomial/Beta over n=210. Src:108/114 correct.
- Harness band: `value_v3.py:4490-4495` `agent_run_leaves` returns only
  `bugHunt` and (tbench.ai) `terminalBench`; `HARNESS_BAND_RULE` `:4482-4487`
  says the same; band applied only to those leaves `:4439-4442`. Src:148
  ("AI Coding Daily and VulcanBench … are not stressed") correct. VulcanBench
  harness is "each vendor's own agent CLI" and AI Coding Daily's "varies by
  model", supporting src:148 "also run in agents" and src:179's model+harness
  list.
- Ranking leaf sets: `data/scores.json` `disjointEvidenceAgreement.
  retainedLeaves.independent` — common {bugHunt, vulcanBench}, max {bugHunt,
  livebench2Overall, vulcanBench}, aicd {bugHunt, aiCodingDaily, vulcanBench,
  argoBench}. Matches src:162 (L3). `deletionSensitivity` ids carry
  `leave-one-source-out` on leave-out:vulcanBench in all three rankings and
  leave-out:argoBench in aicd. Matches src:116 (L5). `v3.sourceClocks` has
  seven entries including VulcanBench (2026-12-15) and Argo-Bench
  (2026-12-22). Matches src:162 (L4).
- `data/plan_cost_routes.json` `evidencePolicy.searchLog`: `singleProvider`
  true on 2 entries incl. the 2026-10-31 two-provider search; `targetedCells`
  true on 6 entries whose scopes name model × plan cells. Supports src:55
  (L7) definitions.

## Check 4 — test assertions — PASS

`git diff HEAD -- tests/` has zero deleted lines; the only change is +42
lines appending seven new tests (tests/test_draft_r249.py:316-360). Nothing
existing weakened or deleted.

| Obj | Test (line) | Presence asserts | Absence asserts |
|---|---|---|---|
| L1 | `test_o209_r4_l1_…` :319 | "S1T reads one source-supported uncertainty, VulcanBench's published per-row standard error"; "Argo-Bench with n equal to its task count" (deviation b); "had no source-supported standard error until O230 added VulcanBench" | "S1T reads no source-supported uncertainty" not in body |
| L2 | `test_o209_r4_l2_…` :326 | "to every agent-run leaf the branch registers (Bug Hunt and a Terminal-Bench gap fill; … are not stressed)"; "transfers to Bug Hunt"; "Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill measure" | "(Bug Hunt, AI Coding Daily and a Terminal-Bench gap fill)" not in body |
| L3 | `test_o209_r4_l3_…` :333 | "(Bug Hunt and VulcanBench in the ValueRank ranking, with LiveBench 2.0 Overall in the max-effort ranking, and with AI Coding Daily and Argo-Bench in the AI Coding Daily ranking;" | "Bug Hunt with LiveBench 2.0 Overall, or Bug Hunt with AI Coding Daily" not in body |
| L4 | `test_o209_r4_l4_…` :338 | "(LiveBench 2.0, AI Coding Daily, VulcanBench, Argo-Bench, the Bug Hunt scoreboard" | none — triage prescribed only "Pin it" for L4; the pinned string fails on pre-fix text |
| L5 | `test_o209_r4_l5_…` :342 | "(Bug Hunt Bench and VulcanBench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily and Argo-Bench in the AI Coding Daily ranking)" | "(Bug Hunt Bench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily in its ranking)" not in body |
| L6 | `test_o209_r4_l6_…` :347 | in rendered draft-r249.md: "until the board's own date of 2026-12-15"; "data of 2026-12-22 at this capture" | "the board (data of 2026-11-20)" not in rendered |
| L7 | `test_o209_r4_l7_…` :353 | "is logged with one of the two marks"; "`targetedCells` marks a search of named model and plan cells" | "is logged with the mark and" not in body |

## Check 5 — render, byte copy, changes extract — PASS

`PATH=…/.venv/bin:$PATH python3 -m valuerank.draft_figures check` exits 0
with no output (the lint is silent when clean). Rendered `draft-r249.md`
differs from HEAD on exactly the same 10 lines as the src (55, 80, 83, 89,
108, 114, 116, 148, 162, 179), with markers resolved (2026-12-15, 2026-12-22).
`cmp draft-r249.md perplexity/draft-r249.md` identical (byte copy).
`perplexity/changes-r249.md` contains every new wording (each new phrase
found once; the L5 parenthetical is split by the extract's was:/NEW: segment
markers, both fragments present; old wordings appear only inside "was:"
segments, as that file's format requires).

## Check 6 — English — PASS

All ten changed sentences read correctly: the src:108 list ("VulcanBench from
a normal …, Argo-Bench with n equal to its task count, …, and AI Coding Daily
with n = 8, …") is grammatical with an unambiguous antecedent for "its task
count"; src:55's semicolon insertion before the closing parenthesis, src:80/83
parentheticals, and src:89's past-tense "had no … until O230 added
VulcanBench" all read naturally in context.

## Check 7 — targeted tests — PASS

```
$ .venv/bin/python -m pytest tests/test_draft_r249.py tests/test_draft_figures.py -q -o addopts="" -p no:cacheprovider
....................................................................     [100%]
68 passed in 3.34s
```

Verdict: PASS
