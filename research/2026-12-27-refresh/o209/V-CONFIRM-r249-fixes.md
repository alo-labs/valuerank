# Verification: O209 confirmation round-2 fixes (N1–N4; N5 owner flag)

Verifier (Ember 1.1 Max, read-only except this file). Worktree HEAD f440a974,
branch claude/project-thread-tepg88; fixes uncommitted vs HEAD. Executor reports
`x-o209-cfix.report.md` and `x-o209-cfix2.report.md` treated as evidence only.
Every check below was re-run independently (git diff/show, `python3 -I` over
JSON/text, `draft_figures check`, targeted pytest). No renders/regen/builds.

## Check 1 — Accepted items implemented per triage Minimal fix; N5 not applied: PASS

Src hunks are exactly three (`git diff HEAD -- draft-r249.src.md` @@ -52, -60, -114).

**N1 (L6 residual, corrected date).** `draft-r249.src.md:55` / `draft-r249.md:55`:
"…had no admitted route until it left the cohort at the 2026-12-17 re-capture
(it had left every ranking at O230; retained one release under O145))" — verbatim
the triage's corrected wording (2026-12-17, not Advisor's 2026-12-26).
`"left the cohort (O230)"` absent (count 0 in src and md).

**N2 (M7 residual, Medium).** `draft-r249.src.md:63` / `draft-r249.md:63`:
"At the 2026-12-26 capture, Claude Fable 5.2 (max) stands 2.27× above the API
high anchor in the ValueRank ranking and 2.62× in Frontier Leaders, both past
the factor-2 limit, and its clipped and unclipped ValueRank API ranks differ
(10 against 14)." — verbatim triage replacement sentence. Old clause
`"stands 2.27× past the factor-2 limit"` absent (count 0).

**N3 (L7 residual).** `draft-r249.src.md:117` / `draft-r249.md:117`:
"…labels are withheld (O187: withheld from the O223 re-capture to O227; issued
from O227 to O230; withheld from O230 to the 2026-12-17 re-capture; issued at
v3.13.0 with the panel at the floor; withheld again from this re-capture)."
Doubled word gone: `"withheld withheld"` count 0. "(O187: …)" parenthesis restored.

**N4 (position + case).** (a) The N2/“today” sentence now sits immediately after
"…could not be cleared by any step of ours." and before "**Listed rows beyond
the anchors (O58)**" (`:63`, both files); `"(10 against 14). on each basis"`
absent (count 0). (b) The "O187;" issue is resolved in the fixer-2 form ordered
by this brief: `draft-r249.src.md:117` reads "…interval labels are withheld,
O187. At the 2026-12-26 capture the panel fell from 8 to 5…" — i.e. comma,
full stop, capital "At", with no stop before "(below E41's"
(`"configurations. (below E41"` count 0; `"O187; At the 2026-12-26 capture"`
count 0; `"O187; at the 2026-12-26 capture"` count 0). This is the triage's
intent (no "; At" solecism, m6 pin keeps capital "At") realised by the sentence
break after "O187" instead of the triage's literal "; at" — the capitalised
dated clause remains a free-standing history sentence (see Checks 2, 6).

**N5 not applied.** The operative clause is untouched by this diff (it appears
only as unchanged context): "the valuation-outside rows E380 sets outside the
gate" still at `draft-r249.md:63`, and the bolded heading unchanged vs HEAD
(`**Valuation-outside rows (E380, 2026-12-27, amending E312 and O120; editor
proposal, pending owner ratification at v3.14.0; if the owner declines, these
rows return to G and this release holds)**`). No recasting to proposal wording
was made; N5 remains the owner's flag, as triaged.

## Check 2 — E380 rule byte-identical to cfad58e2 apart from round-1 changes; heading followed directly by "on each basis": PASS

Compared `git show cfad58e2:…/draft-r249.src.md` with the worktree src, bounded
from "on each basis, the clip-gate population G" to the rule end.

- Old rule (cfad58e2, ends "…could never clear."): "on each basis, the
  clip-gate population G (E312) also excludes a ranked row whose configuration
  fails the valuation part of anchor eligibility: E170 outcome 3 or 4
  (valuationGate.outcome not in GATE_SCORED: GATE_NOT_IN_FORCE or
  GATE_UNVERIFIED) and, from the anchor freeze that applies it, an O94 pricing
  omission (aa_cost_caveat(row) true). No re-freeze can take such a row as a
  reference (E184), so the O120 remedy cannot reach it (analog of O157 and
  O29). The row stays ranked, is scored on the frozen anchors with its cost
  score clipped to 0-100, and keeps its flags and its E183/E222 blocker
  treatment unchanged. It is listed per gate entry with its reason, cost, side
  (above/below), factor to the anchor, whether it exceeds the factor-2 limit,
  its unclipped cost score and value, and the rank it would have without
  clipping. A non-holding review flag fires when the valuation-outside rows
  beyond an anchor exceed max(1, 10% of the ranking's ranked rows on that
  basis), or when any such row's clipped and unclipped ranks differ. O120's
  remedy applies to anchor-eligible rows. Why partial rows stay in G: an E37
  partial-evidence row can be fixed by data at the next capture, while an
  outcome-3/4 basis cannot be fixed by anything in our control, so a hold
  seated on it could never clear."
- Worktree rule is **byte-identical to HEAD's committed rule** (`HEAD rule ==
  WORK rule: True`, 1325 chars). The only cfad58e2→worktree deltas are the two
  round-1 (f440a974) changes, present identically in HEAD: (i) "side
  (above/below)" → "side (above, below or inside)" (first divergence at char
  680); (ii) "could never clear." → "could not be cleared by any step of
  ours." No round-2 hunk touches the rule text.
- Heading adjacency: cfad58e2 src read `…(O120)**: on each basis, …`. HEAD read
  `…holds)**: At the 2026-12-26 capture, … stands 2.27× past … (10 against
  14). on each basis, …`. Worktree reads `…holds)**: on each basis, the
  clip-gate population G (E312) also excludes …` — the bolded heading is
  followed directly by lower-case "on each basis", restored exactly. PASS.

## Check 3 — Every number matches the data: PASS

`data/scores.json` (python3 -I):

| Draft claim | Data | Match |
|---|---|---|
| 2.27× (ValueRank/common) | `v3.gates.clip.api[0].valuationOutsideGate` row `claude-fable-5-2`: `beyondFactor 2.266090159930984` → 2.27 | ✓ |
| 10 against 14 | same entry: `clippedRank 10`, `unclippedRank 14` | ✓ |
| 2.62× (Frontier Leaders/max) | `v3Tracks.max.gates.clip.api[0].valuationOutsideGate` row `claude-fable-5-2`: `beyondFactor 2.6155432845780786` → 2.62 | ✓ |

Both are cost÷high-anchor multiples, so "above the API high anchor … both past
the factor-2 limit" is the correct reading (triage N2).

Carbon (`gemini-4-carbon`, `git show <tag>:data/scores.json`): at **v3.12.0**
`models[28].aaFrontierTier = "near"` (still a cohort row after O230); at
**v3.13.0** `models[34].aaFrontierTier = "left cohort"` (one of the nine O145-
retained rows, `AGENTS.md:29`); at HEAD it is absent from `models`. Hence exit
at the 2026-12-17 re-capture with O230 ranking-exit + one-release O145
retention, exactly as rewritten. PASS.

## Check 4 — Test assertions (git diff HEAD -- tests/): PASS

Complete assertion diff for `tests/test_draft_r249.py` (no other test file
changed):

| Line (worktree) | Change | Classification |
|---|---|---|
| 212 | Re-pin: "stands 2.27× past the factor-2 limit in the ValueRank ranking and 2.62× in Frontier Leaders, and … differ (10 against 14)" → "stands 2.27× above the API high anchor in the ValueRank ranking and 2.62× in Frontier Leaders, both past the factor-2 limit, and … differ (10 against 14)" | Required re-pin (triage N2, ex-:212) |
| 213 | `+ assert "stands 2.27× past the factor-2 limit" not in body` | New (N2) |
| 214 | `+ assert "(10 against 14). on each basis" not in body` | New (N4) |
| 255 | Re-pin: "had no admitted route until it left the cohort (O230)" → "had no admitted route until it left the cohort at the 2026-12-17 re-capture (it had left every ranking at O230; retained one release under O145)" | Required re-pin (triage N1, ex-:253) |
| 256 | `+ assert "left the cohort (O230)" not in body` | New (N1) |
| 263 | `+ assert "withheld withheld" not in body` | New (N3) |
| 264 | `+ assert "O187; At the 2026-12-26 capture" not in body` | New (N4) |
| 265 | `+ assert "configurations. (below E41" not in body` | New (fixer-2 guard vs first fixer's workaround) |
| 266 | `+ assert "withheld, O187. At the 2026-12-26 capture the panel fell" in body` | New (fixer-2 wording pin) |
| 200 (m6) | No net change vs HEAD: worktree line 200 is byte-identical to `git show HEAD:tests/test_draft_r249.py:200` ("At the 2026-12-26 capture the panel fell from 8 to 5…", capital At). The first fixer's lower-casing was fully reverted by fixer 2. | Restored committed text ✓ |

No assertion was removed or weakened: the two `-` lines are the two authorised
re-pins, each replaced by a strictly longer, more specific pin plus a negative
pin for the old wording. All other pins (incl. the m6 pin and the L7 chronology
pin at :261) are untouched.

## Check 5 — Renders/copies: PASS

- `PATH=…/.venv/bin:$PATH python3 -m valuerank.draft_figures check` → exit 0
  (OK, no output). Draft is the render of the src.
- `cmp draft-r249.md perplexity/draft-r249.md` → identical (both 469237 bytes).
- `perplexity/changes-r249.md` contains the new wording: "left the cohort at
  the 2026-12-17 re-capture" (:126), "stands 2.27× above the API high anchor"
  (:146, with "both past the factor-2 limit", old clause count 0), "withheld,
  O187. At the 2026-12-26 capture the panel fell" (:240), "labels are withheld
  (O187:" (:242), "withheld withheld" count 0. Perplexity draft mirrors all at
  :55/:63/:117.

## Check 6 — English reads correctly; "Today:" list intact: PASS

- N1: "…had no admitted route until it left the cohort at the 2026-12-17
  re-capture (it had left every ranking at O230; retained one release under
  O145))." Grammatical; nested parenthesis closes before the outer one. ✓
- N2/N4: "…could not be cleared by any step of ours. At the 2026-12-26 capture,
  Claude Fable 5.2 (max) stands 2.27× above the API high anchor in the
  ValueRank ranking and 2.62× in Frontier Leaders, both past the factor-2
  limit, and its clipped and unclipped ValueRank API ranks differ (10 against
  14)." Clean; the heading→rule "on each basis" lower-case continuation reads
  as the cfad58e2 original. ✓
- N3: "…labels are withheld (O187: withheld from … to O227; issued …; withheld
  again from this re-capture)." Clean chronology parenthesis. ✓
- Workload bullet (`:117`): "Today: max-effort ranking undefined (panel too
  small) on 5 configurations (below E41's eight-configuration floor, so the
  statistic cannot be computed and Frontier Leaders' interval labels are
  withheld, O187. At the 2026-12-26 capture the panel fell from 8 to 5 ranked
  configurations: Claude Opus 5.5 (max) left the cohort, and GPT-6.1 Sol (max)
  and GPT-6.2 Astra (max), carried stubs with no AA leaves (E370), became
  listed rows), AI Coding Daily ranking 0.38 on 10 (below the pre-registered
  threshold, so its README section carries the warning)." — the "Today:" list
  sentence is intact through the parenthesis to the AI Coding Daily item; the
  inner full stop before "At" is a sentence break inside the parenthesis, which
  is the lint-required form and reads correctly. ✓

## Check 7 — Targeted tests pass: PASS

```
$ .venv/bin/python -m pytest tests/test_draft_r249.py tests/test_draft_figures.py -q -o addopts="" -p no:cacheprovider
......................................................                   [100%]
54 passed in 3.18s
```

## Notes (not failures)

- `subagent-model-scores.csv` (+4 rows) is modified in the worktree but is
  outside the owned set and unrelated (both fixer reports flag it as
  pre-existing); not assessed here.
- Untracked `o209/CONFIRM-r249.md` and `o209/T-CONFIRM-r249.md` are inputs, not
  fix outputs.

Verdict: PASS
