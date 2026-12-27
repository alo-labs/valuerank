**WBS 5 neighbour watch — complete**

- **Files changed:** `research/2026-12-27-refresh/notes/wbs5-neighbours.md` only (new, 150 lines). No other repository file touched; nothing committed.
- **Red/green:** Not applicable — this is a dated evidence note with no code/behaviour change, so no test was written or run (labelled here rather than inventing test evidence).

**Findings (all fetched 2026-12-27 ~07:28Z via plain HTTPS, HTTP 200 unless noted):**
- **RemakeBench** — unchanged: Capacity Index still the 25 Sep 2026 snapshot (~$2,155/wk Max 20×, ~$1,532/wk Pro 20×), matching `data/plan_allowance_measurements.json`. No update.
- **Wokey** — **new week exists** (2026-12-14→12-21, data updated 2026-12-21): Pro $213/wk (32 accts), Ultra $2,045/wk (13 accts); Max 5× unchanged at $785/wk. **Would change O235 figures** (Pro ≈44.42×→≈46.2×, Ultra ≈42.77×→≈44.3×) — raised as a decision, with exact fields named in the note (`wokey-2026-12-14`, routes `claude-pro-wokey-o235`/`claude-max20x-wokey-o235` fields, donor-derived routes, and the `plan_allowance_measurements.json` Wokey rows). Not applied.
- **BenchLM** — homepage/methodology live, still a list-price aggregator; no positioning-relevant change. Guessed path `/best-value` returned exact `HTTP Error 404: Not Found` (recorded in note). No update.
- **Klu** — benchmarks page live (32 benchmarks); no subscription-plan value join found. Klu is not named in `positioning.py` `NEIGHBOURS`, so copy/list unchanged.
- **SuperCLUE** — plain fetch still returns only the page title (client-rendered shell), exactly the recorded gap; quadrant remains secondary-only. No update.

**Deviations:** none from PLAN.md WBS 5. **Open question for Orchestrator:** whether to adopt the new Wokey week for Pro/Ultra (owner decision per WBS 5) — fields are itemised in the note.

<!-- tool calls: {"ctx_read": 1, "ctx_grep": 1, "bash": 7, "write": 1} -->
