**Files/symbols changed (owned files only)**
- `research/2026-12-27-refresh/plan/anthropic-fable-haiku/check_deliverables.py` — M1 block (~lines 155–167): added `team_fable`, `ent_fable`, `team_haiku`, `ent_haiku` probes; `reg_ok` now requires `applies()` True for Claude Pro, Claude Team (standard seats) and Claude Enterprise (standard legacy seats) × `claude-fable-5-2`, and False for those plans × `claude-haiku-5-5` and Claude Max 5x × `claude-fable-5-2`; detail/name strings corrected to “Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only”. Added new structural check asserting README.md and reports.json no longer contain `"Pro x Fable 5.2 only"`.
- `research/2026-12-27-refresh/plan/anthropic-fable-haiku/README.md:33` — “applies() reaches Pro x Fable 5.2 only” → “applies() reaches Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only”.
- `research/2026-12-27-refresh/plan/anthropic-fable-haiku/reports.json:418` (`registryGuard`) — “applies to Anthropic Claude Pro x Fable 5.2 only” → “applies to Anthropic Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only”.

No verdict, value, or archived source changed; no MANIFEST rows reference these three files, and the checker’s manifest SHA-256 recomputation (119 rows) passes.

**TDD evidence**
- Extended M1 (retrospective coverage): ran `cd .../anthropic-fable-haiku && python3 -I check_deliverables.py`. The extended `applies()` assertions already passed against the existing record (plans Pro/Team-standard/Enterprise-standard-legacy, `modelIds: [claude-fable-5-2]`) — recorded as retrospective coverage, not red, as instructed.
- Red: same command after adding the shorthand-absence assertion (before wording fix):
  ```
  FAIL  README.md and reports.json no longer contain 'Pro x Fable 5.2 only' shorthand
  structural failures: 1; substantive failures: 0
  EXIT:1
  ```
- Green (after wording fix): same command:
  ```
  PASS  changeRecords load via plan_admission.profile_records/splitting/check_directions and applies() scopes Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only (M1)
  PASS  README.md and reports.json no longer contain 'Pro x Fable 5.2 only' shorthand
  ...
  structural failures: 0; substantive failures: 0
  EXIT:0
  ```

**Deviations:** None. (The remaining `"Pro x Fable 5.2 only"` literal exists only inside `check_deliverables.py` as the test needle itself.)

**Open questions:** None.

<!-- tool calls: {"ctx_ls": 1, "ctx_read": 2, "ctx_grep": 1, "bash": 5, "edit": 3} -->
