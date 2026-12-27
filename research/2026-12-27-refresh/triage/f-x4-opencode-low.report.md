**Files/symbols changed (owned `plan/opencode-go/` only; other diffs in worktree are other lanes')**
- `check_deliverables.py`: added 3 structural assertions (L1/L2 block before not-reached.tsv checks): no xhigh/max in any Luna cohort-effort phrase (existing route-id segments excluded); no `11/11` in `search-log-entry.json`; every `0 eligible` occurrence in stage1–4 READMEs + `search-log-entry.json` carries “reached venues”.
- `stage1/README.md:3,31`: cohort Luna efforts now `(low/medium/high)` per `aa/cohort.json`; line 31 now reads “5 existing routes `opencode-go-gpt-6-luna{,-low,-medium,-high,-xhigh}-dollar-limit` (existing route ids, not cohort cells)”. Per-cell verdicts (:52–54) and outcome line (:56) venue-bounded naming Reddit/X/LINUX DO.
- `stage2/README.md:21`, `stage4/README.md:39–47,51,53`: all zero-summary lines venue-bounded (“among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable)” / stage1–2 shorthand “Reddit, X, LINUX DO unreachable”).
- `README.md:21,59–61`: bare “0 eligible” stage-summary lines venue-bounded likewise.
- `search-log-entry.json:31`: “11/11 substring-verified” → “10/11 raw-exact, 1 exact against the parsed text after JSON unescaping, per stage3/README.md”; stage-3 outcome also venue-bounded.

**Red**
Command: `python3 -I research/2026-12-27-refresh/plan/opencode-go/check_deliverables.py` → exit 1, 3 FAILs:
- `no xhigh/max in any Luna cohort-effort phrase … [stage1/README.md:31: GPT-6 Luna (gpt-6-luna + low/medium/high/xhigh)]`
- `no '11/11' in search-log-entry.json`
- `every '0 eligible' … [stage1/README.md:52; :53; :54; stage4/README.md:39; :40; :41 …]`

**Green**
Same command → exit 0; all 3 new checks PASS; `structural failures: 0; substantive failures: 0`. MANIFEST recompute inside checker: 94 rows, SHA-256 + bytes PASS (no archived source changed; no verdict/route value changed).

**Deviations:** none. **Open questions:** none.

<!-- tool calls: {"ctx_read": 2, "ctx_ls": 1, "bash": 5, "edit": 1} -->
