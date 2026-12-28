PASS — verification complete. Report written to `/Users/shafqat/projects/valuerank-lanes/run/v-f-x4-claude-incr.report.md` (only file written; all probes on `/private/tmp/vfx4mut/` copies).

Per check:
1. **Objections — PASS:** H1 fixed (Huryn copy + MANIFEST row `stage1/MANIFEST.tsv:34`, checker carried-window `:104-114`, exact `searchedOn` `:177`); M1 fixed (`proposeToRegistry:false` `reports.json:417`, `plansScope:420`, `modelIds:421`); M2 fixed (sensitivity sentence `reports.json:44`, flags `:150` — all 4 O86 bases recomputed discordant); L1 (119 rows/95 sha, dedupe verified), L2 (`stage4/README.md:48-50`, 10 rows), L3 (3 candidates `reports.json:339/358/377`), L4 (instants in `search-log-entry.json:10`, all verified in TSVs; stage3 explained `stage3/README.md:9-11`); L5 correctly unpadded.
2. **Checker — PASS:** exit 0 in lane (0/0 failures); 9/9 mutations (searchedOn, dup row, Huryn deletion, M2 strip, M1 flag, M1 scope, L3 removal, L4 gut, L2 row9) exit 1 on the `/tmp` copy.
3. **Huryn — PASS:** `cmp` byte-identical, sha `1d71ce26…` both copies and MANIFEST.
4. **plan_admission — PASS (Low wording residual):** my rerun: loads, `splitting()==[]`, True only for Anthropic `/Claude Pro/claude-fable-5-2` among Pro/Max cells (also Team-standard/Enterprise-legacy × Fable — the record's intended plans; shorthand noted).
5. **vs HEAD — PASS:** only `cells[2].verdict` append; all `existingRoute`/`admittedCells`/report values unchanged; 119 MANIFEST rows recomputed, 0 mismatches; removed rows same path+sha.
6. **final_report.md — PASS:** unedited (`f625df72…` = HEAD), hashed pipeline artifact, disclosed `stage4/README.md:62`, run-verify 14/14.
7. **Scope — PASS:** lane-only diff (11 files + Huryn copy); outside changes are parallel lanes; `__pycache__/` gitignored (`.gitignore:8`).

**Verdict: PASS.** Two Low residuals for Orchestrator (WBS 4.3 must honour `proposeToRegistry` — no code reads it yet; "Pro × Fable only" shorthand) — neither blocks.

<!-- tool calls: {"ctx_ls": 2, "ctx_read": 7, "read": 3, "bash": 16, "write": 1} -->
