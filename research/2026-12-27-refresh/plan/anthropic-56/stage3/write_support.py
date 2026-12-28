#!/usr/bin/env python3
"""Write stage-3 supporting artifacts (scope/outline/plan/triangulation/critique/
decision/handoff/vloop/not-reached/queries/README). Run: python3 -I write_support.py"""
import datetime as dt
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
Q = ("What measured end-user allowance do Claude Opus 5.6 and Claude Sonnet 5.6 get on "
     "Claude Pro, Max 5x and Max 20x from reports measured 2026-11-27..2026-12-27, and did "
     "Anthropic change any limit, price, metering, credit or availability term with or since "
     "the 5.6 launch (2026-12-21) or since 2026-12-17?")

Files = {}

Files["scope.md"] = f"""# Scope — Anthropic 5.6 plan allowances (stage 3, deep mode)

Question: {Q}

Cells: Opus 5.6, Sonnet 5.6 (efforts pooled, O87) × Pro / Max 5x / Max 20x (6 cells), plus Free, Team standard/premium, Enterprise rows. Window 2026-11-27..2026-12-27; readings after the cutoff queued.

Eligibility (from stages 1–2, user-confirmed assumptions): dated meter fraction tied to API-priced dollars/tokens same span, ONE named 5.6 model, ONE named tier; five-hour never converts; weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); reset-spanning excluded (O112); archived SHA-256 copy required (O165); provider marketing never counts.

Structural boundary: both models launched 2026-12-21, so every possible dated 5.6 reading lies inside the temporary 2x holiday limits (to 2027-01-03) and overlaps the banked-reset grant (usable to 2026-12-24).
"""

Files["outline.md"] = """# Outline

1. Plan terms (launch availability, API prices, standing ratios, holiday offer terms)
2. End-user reports in window (GitHub candidates screened; HN/Bluesky sweeps)
3. Timing constraint (launch date vs offer windows)
4. Per-cell verdicts
"""

Files["research-plan.md"] = """# Research plan (deep mode, 9 phases)

- DR-SCOPE: cells/window/eligibility as in scope.md.
- DR-PLAN: reuse stage-1/2 archives; verify every quote as substring; no new fetches except copies.
- DR-RETRIEVE: stages 1–2 (official pages, HN, Bluesky, GitHub claude-code).
- DR-EVIDENCE: 12 quotes across 8 sources (evidence.jsonl), substring-verified by build_stage3.py.
- DR-ANALYZE: screen candidates (mixed-model, reset, unpriced) → 0 eligible.
- DR-CLAIMS: 10 factual claims (claims.jsonl), verify_claim_support pass.
- DR-DRAFT: research_report.md; validate_report PASSED with 1 warning (recommended sections).
- DR-CRITIQUE: 2 cycles (critique.md).
- DR-PACKAGE: decision-record.md, handoff.md, vloop-rollup.json.
"""

Files["triangulation.md"] = """# Triangulation

- 2x limits + reset: launch post (S-LAUNCH) × promotion-terms page (S-PROMO) × Wokey tracker text × HN comment 50997753 × Bluesky fur1os — independent agreement; provider pages primary.
- API prices unchanged: launch post × API pricing page (identical rows) × pricing page model cards.
- Both models on Pro: launch post availability sentence; no contrary source. (Free: Sonnet default only.)
- Meter behaviour under the offer: GitHub #119769 disputes full half-count application (22% actual vs 14% predicted); #119229 reports a stuck meter the day the offer began. Both are end-user observations of the same mechanics from different accounts — direction agrees (offer observable), magnitude disputed. Neither is single-model, so neither enters a cell.
- Absence of single-model priced readings: HN (6+4 queries, 0), Bluesky (4+4 queries, 0 priced), GitHub claude-code (203+7+18 searched, 3 meter-tied, all screened out), Reddit unreachable. Convergent absence, stated with the Reddit gap.
"""

Files["critique.md"] = """# Critique (2 cycles, by hand)

Cycle 1:
- C1: Executive-summary claim "no standing change" needed the primary promo page, not only the launch post → S-PROMO added as its own source with 2 quotes.
- C2: #119769 described as "measurement" without the mixed-model/reset screens in the summary → screens moved into §2 and the summary.
- C3: Report draft failed validate_report (missing Recommendations/Bibliography) → added both sections (template parity), re-validated PASS (1 warning).

Cycle 2:
- C4: Quote check — 1 of 12 quotes initially missed (straight vs curly apostrophe in the launch post); corrected to the archived bytes ("We’re offering…"), re-verified 12/12.
- C5: Timing argument (§3) could be read as excusing thinner search; retained the explicit reached/not-reached lists so the absence claim stays falsifiable, and stage 4 retried Reddit.
- Residual: Reddit/X gap declared in Limitations; no cell verdict depends on unreached venues being empty — each reached candidate was screened on its own text.
"""

Files["decision-record.md"] = """# Decision record

- DECIDE-1: No 5.6 cell admitted. Eligible reports = 0 in all six cells; plan-scope rows = 0 priced reports (Enterprise = usage at API rates, no allowance).
- DECIDE-2: Propose three typed change records for the release (reports.json only): (a) temporary 2x limits 2026-12-21..2027-01-03 (limit, favourable, temporary); (b) one banked reset usable to 2026-12-24 (reset); (c) Opus 5.6 + Sonnet 5.6 availability on all paid plans incl. Pro, Sonnet 5.6 Free default (availability, favourable). API prices unchanged ($4/$20, $2/$10) — no price record.
- DECIDE-3: GitHub #119769 is corroboration only (mixed-model + reset-spanning, O112). #119994/#119229 ineligible (unpriced / broken meter, split unstated).
- Reopen: re-run the 5.6 cells for readings after 2027-01-03 (standing limits) in the next refresh.
"""

Files["handoff.md"] = f"""# Handoff to stage 4

- Question unchanged ({Q}).
- Stage 4 must: (1) run the HyperResearch 16-step pipeline by hand over stages 1–3 archives + fresh HN/Bluesky/Arctic-retry/GitHub sweep; (2) independently re-screen #119769-class candidates; (3) confirm no post-2026-12-17 standing change; (4) keep the Reddit gap explicit if Arctic Shift is still down.
- Artifacts here: sources.jsonl (8), evidence.jsonl (12 quotes, 12/12 substring-verified), claims.jsonl (10 factual, verify pass), research_report.md (validate PASS, 1 warning), MANIFEST.tsv (copies).
- Written {NOW}.
"""

Files["vloop-rollup.json"] = """{
  "workflow": "WF-SILVER-DEEP-RESEARCH",
  "mode": "deep",
  "cycles": [
    {"cycle": 1, "findings": ["promo page as primary source", "candidate screens in summary", "report sections fixed"], "resolved": true},
    {"cycle": 2, "findings": ["apostrophe quote correction (12/12 verified)", "absence claim kept falsifiable"], "resolved": true}
  ],
  "claims": {"total_factual": 10, "supported": 10, "unsupported": 0, "contradicted": 0},
  "validate_report": "PASSED with 1 warning (recommended sections Counterevidence Register, Claims-Evidence Table)",
  "outcome": "0 eligible reports; no cell admitted; 3 typed change records proposed"
}
"""

Files["not-reached.tsv"] = """2026-12-26T23:47Z\tarctic-posts-ClaudeAI-opus56-r.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeAI&after=1795737600&before=1798416000&query=Opus+5.6&limit=100\tHTTP 500 (stage2 retry; host 301-loops)
2026-12-26T23:47Z\tarctic-posts-ClaudeCode-sonnet56-r.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeCode&after=1795737600&before=1798416000&query=Sonnet+5.6+weekly&limit=100\tHTTP 301 loop (stage2 retry)
2026-12-26T23:47Z\tarctic-author-Apprehensive-r.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?author=Apprehensive_Sky5123&limit=50\tHTTP 301 loop (stage2 retry)
 search-cli\tsearch-cli ('search' binary) not installed in this Pi session; curl fallback used (recorded in run_manifest.json)
"""

Files["queries.md"] = """# Stage 3 queries
Reuses stage 1–2 query logs (../stage1/queries.md, ../stage2/queries.md). Stage-3-specific fetches: none new beyond copying stage-1/2 archives for quote verification; triangulation is over archived copies. One extra primary page was fetched in stage 2 after the GitHub reporter cited it (support article 19096155).
"""

Files["README.md"] = """# Stage 3: Silver Bullet Deep Research (deep mode) — Anthropic 5.6 (2026-12-27)

Skill: `silver-deep-research` (deep, default) from `/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research`, run by hand in this lane folder per brief (no sandbox outside the owned folder; working files here). search-cli absent → curl fallback recorded in `run_manifest.json`. Human checkpoints skipped (no user to ask), recorded.

Artifacts: `scope.md`, `research-plan.md`, `sources.jsonl` (8), `evidence.jsonl` (12 quotes, each verified as an exact substring of its stage-1/2 archived copy — 12/12 after one apostrophe correction to the archived bytes), `claims.jsonl` (10 factual claims; `verify_claim_support.py`: 10 supported, 0 unsupported — JSON in `validation/`), `research_report.md` (`validate_report.py` PASSED with 1 warning: recommended sections), `triangulation.md`, `critique.md` (2 cycles), `decision-record.md`, `handoff.md`, `vloop-rollup.json`. Archives: `archive/` (8 relied pages, byte-identical copies, hashed in `MANIFEST.tsv`).

Outcome: triangulates stages 1–2 without admitting any cell — 0 eligible reports in all six 5.6 cells (the one priced measurement is mixed-model and reset-spanning, O112-excluded); freshness: three typed records proposed (temporary 2x limits, banked reset, 5.6 availability incl. Pro), API prices unchanged, no standing change since 2026-12-17.
"""

for name, content in Files.items():
    (HERE / name).write_text(content, encoding="utf-8")
print(f"wrote {len(Files)} stage-3 support files at {NOW}")
