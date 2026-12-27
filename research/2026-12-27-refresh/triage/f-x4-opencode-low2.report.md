Applied O1–O4 + README:58 minor in `research/2026-12-27-refresh/plan/opencode-go/` only. No commit; no verdict/route/MANIFEST change (checker: 94/94 shas recompute).

**Red (TDD, checker extended first per O4)**
```
python3 -I check_deliverables.py  → RED EXIT=1
  FAIL every '0 eligible' … [stage3/research_report.md:31; :32; :33; stage3/vloop-rollup.json:10; stage3/decision-record.md:3 (bare 'Eligible reports = 0'); stage3/research-plan.md:7]
  FAIL no literal 'substring-verified' claim [stage3/handoff.md, stage3/research-plan.md]
  FAIL README.md:58 stage-1 bound names Reddit/X/LINUX DO
```

**Objections applied (file:line)**
- **O1** — `stage3/research_report.md:31-33`: all three bullets now `0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) …`. Text held in template: `stage3/write_support.py` (embedded `Files["research_report.md"]`, ~L107) — `research_report.md` was hand-held, no generator held it.
- **O2** — `stage3/handoff.md:5`, `stage3/critique.md:9`, `stage3/vloop-rollup.json:6` (+ templates `stage3/write_support.py:59,74,82` and `research-plan.md` L36/L38): `11/11 substring-verified` / `re-verified 11/11` → `10/11 raw-exact; the 11th exact against the parsed text after JSON unescaping, per README.md`. Claims-support phrasing kept legitimate: `verify pass: 11 supported, 0 unsupported`. `grep substring-verified stage3/*.md stage3/*.json` → none.
- **O3** — `stage3/vloop-rollup.json:10` (+ template `write_support.py`): outcome now `0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable); no cell admitted; …`. Also bounded the same unbounded forms the Verifier's O4 scope implies: `stage3/research-plan.md:7` (`→ 0 eligible …`) and `stage3/decision-record.md:3` (`Eligible reports among reached venues = 0 …`).
- **O4** — `check_deliverables.py` (zero-verdict block ~L190-220): stage3 artifacts (`research_report.md, handoff.md, critique.md, vloop-rollup.json, decision-record.md, research-plan.md, README.md`) added to coverage; every `0 eligible` occurrence checked via `re.finditer` (no first-occurrence masking, no `break`); bare `eligible reports = 0` checked; literal `substring-verified` banned in stage3 artifacts. `11 supported` not banned.
- **Minor** — `README.md:58`: stage-1 line now `0 eligible among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable)`.

**Regeneration / byte-identical**
`python3 -I stage3/write_support.py` (wrote 12 files). Re-run within same second: `diff` of sha256 of `research_report.md, handoff.md, critique.md, vloop-rollup.json` before/after → identical. Note: `handoff.md` embeds `Written {NOW}` from the template, so a re-run in a later second differs only on that timestamp line (inherent to the original template; content otherwise byte-identical).

**Green**
```
python3 -I research/2026-12-27-refresh/plan/opencode-go/check_deliverables.py → GREEN_EXIT=0
  PASS every '0 eligible' … at EVERY occurrence
  PASS no literal 'substring-verified' claim in stage3 artifacts
  PASS README.md:58 stage-1 bound names Reddit/X/LINUX DO
  … structural failures: 0; substantive failures: 0
```

**Silver Bullet validators (same invocations named in stage3/README.md)**
- `validate_report.py --report stage3/research_report.md` → `VALIDATION PASSED (with warnings)` (1 warning: recommended sections), exit 0.
- `verify_claim_support.py verify --dir …/opencode-go/stage3` (cwd = skill scripts dir; `python3 -I` fails to import `extract_claims` — pre-existing, recorded in `validation/verify-attempt.txt`) → `{"status":"pass","verified":11,"supported":11,"factual_unsupported":0,…}`, exit 0. **11 supported, 0 unsupported still holds.**

**Deviations / open questions**
- `research_report.md` had no generator template; embedded its text into `write_support.py` so regeneration reproduces it (behaviour-preserving).
- `handoff.md` regeneration timestamp caveat above. `verify_claim_support verify` was run without `-I` (script-dir cwd) per its import requirements; output unchanged (11/0).


<!-- tool calls: {"ctx_read": 6, "ctx_ls": 1, "bash": 13} -->
