Round-14 review (read-only). Diff rev13→rev14 touches only the title and WBS 4.3. All file/line citations in the new text were verified against the code/registry (e4c `apply_plan_registry.py`, `plan_admission.py`, `plan_routes.py`, `value_v3.py`, `data/plan_cost_routes.json`, `plan/freshness/MANIFEST.tsv`).

## Round-13 accepted objections

- #1 fixed
- #3 fixed
- #4 fixed

(#1: `notes` rewritten to name `gpt-6.3-astra-low` "as e4c rewrites notes, apply_plan_registry.py:355-372" — verified, the e4c clone loop is at :359-381 with the notes assignment at :372; `planLabel` left alone, and siblings' labels are indeed effort-neutral; test asserts both clauses. #3: "no existing `announcedChanges` item matches any new record … so none is edited" — verified against the registry's four items (two OpenAI shared-allowance, the already-typed Anthropic credit expiry, the Google Argon/Carbon item). #4: `splitting()`/`applies()`/synthetic-partition test present as narrowed; `applies()` confirmed true for all 9 Kimi plans in `plan_reports.json`. See new objection 1 on the partition half.)

## New objections

1. **Location:** WBS 4.3, red tests (Kimi partition test). **Problem:** "a synthetic Kimi report dated after 2026-12-26 gets a `partition()` index one higher than an existing pre-split report on the same plan" is not implementable as worded without luck. Simulation against live `plan_admission.partition`: most existing Kimi reports return `None` under the *old* splits too (they span the 2026-10-24 split day), and 5 of the 9 Kimi plans in `plan_reports.json` (Kimi Plus, Plus/Pro/Ultra/Max new-CN) have *zero* reports with a defined partition — for any of those choices "one higher" is undefined. The synthetic side has the same trap: without `windowStart`, `window()` assumes the meter period ending on `windowEnd`, so a month/week synthetic dated 2026-12-28 spans back across the 2026-12-26 split and returns `None`. **Breaks:** "a change detected on any Kimi plan splits every Kimi plan" (O84) — the test meant to pin O84 can fail or be quietly weakened depending on exemplar choice. **Fix:** name a concrete exemplar pair that works (e.g. existing `kojimako-allegro-5h-1025`: partition 1 with and without the new record → synthetic with `windowStart: 2026-12-27`: partition 2) and require `windowStart` after 2026-12-26 on the synthetic. **Severity: Low** (test-only; the `applies()`/`splitting()` half is sound — verified the record as scoped applies to every Kimi plan and to exactly one route, `opencode-go-gemini-4-argvon-dollar-limit`, on the provider side).

2. **Location:** WBS 4.3, Astra-low routes ("copying the sibling Astra effort routes field for field"). **Problem:** the narrowed fix addresses `notes` but not `checkedOn`. Every sibling carries `checkedOn: 2026-12-17`, and the cited e4c precedent explicitly sets `r["checkedOn"] = CUTOFF` on clones (`apply_plan_registry.py:371`). A literal field-for-field clone publishes four new routes claiming last checked 2026-12-17. No production code reads `checkedOn` (`plan_routes.py`: "`checkedOn` is an editorial event and never restarts the clock"), so this is record hygiene only. **Breaks:** the plan's own cited precedent — "as e4c rewrites notes, apply_plan_registry.py:355-372" — whose clone block also resets `checkedOn`. **Fix:** state `checkedOn` = the 4.3 apply date (D), as e4c does. **Severity: Low.**

## Checked, no objection

- E375 (unchanged in rev14, re-verified): Argon `capturedOn` clock via `provider_dollar_limit` (`plan_routes.py:199/:246` ✓), MANIFEST.tsv:10 (opencode-go-docs) and :18 (SemiAnalysis) hashes ✓, `singleProvider` staged entries with exact provider strings (`value_v3.py:793-797`, `:843-848` ✓; "OpenCode Go (O198)" matches past searchLog entries ✓), OpenCode record scoped by `modelIds` applies to only the Argon route ✓, adverse record does not flag the re-captured route (`check_change_records` skips non-controlled kinds without a label; `adverse_hull` gated on `label_denied`) ✓.
- E371/E372 citations in the unchanged text re-verified (`plan_routes.py:41`, `:401-402`, `:155-160`, `:683-685`, `:802-805`; donor `valueMultiple` 11.48 / lower 10.92 ✓).
- Tiers: WBS 4.3 remains high after the rev14 additions — apt; no tier objection. No rejected objection re-raised (Helium scoping not re-raised; no new evidence).

**Count: Critical 0, High 0, Medium 0, Low 2 (new).**

<!-- tool calls: {"ctx_read": 6, "bash": 21} -->
