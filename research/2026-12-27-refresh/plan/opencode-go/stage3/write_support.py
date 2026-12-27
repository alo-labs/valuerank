#!/usr/bin/env python3
"""Write stage-3 supporting artifacts. Run: python3 -I write_support.py"""
import datetime as dt
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
Q = ("What measured end-user allowance do the cohort models OpenCode Go serves "
     "(GPT-6 Luna, Muse Ember 1.1, disputed Tencent Hy4 Flash) get on OpenCode Go, "
     "Go Plus and Go Teams from reports measured 2026-11-27..2026-12-27, and did "
     "OpenCode Go change any limit, price, metering or availability term since 2026-12-17?")

Files = {}
Files["scope.md"] = f"""# Scope — OpenCode Go plan allowances (stage 3, deep mode)

Question: {Q}

Cells: GPT-6 Luna, Muse Ember 1.1, disputed Hy4.1/Tencent Hy4 Flash (efforts pooled, O87) × OpenCode Go ($10), Go Plus ($40), Go Teams ($20/member) = 9 cells. Window 2026-11-27..2026-12-27; readings after the cutoff queued.

Eligibility (from stages 1–2, user-confirmed assumptions): dated meter fraction tied to API-priced dollars/tokens same span, ONE named cohort model, ONE named Go tier; five-hour never converts; weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); reset-spanning excluded (O112); archived SHA-256 copy required (O165); provider marketing/published quotas never count.

Structural boundary: the Go meter is a shared dollar allowance across models, and the published per-model dollar limits are Part A terms (O198), not measurements. Muse Ember 1.1 joined Go only 2026-12-16.
"""
Files["outline.md"] = """# Outline

1. Plan terms (fees, 20%/50% windows, shared allowance, region caveat)
2. End-user reports in window (tracker candidates screened)
3. The hy4-flash O8 dispute (API name/date vs AA model)
4. Per-cell verdicts
"""
Files["research-plan.md"] = """# Research plan (deep mode, 9 phases)

- DR-SCOPE: cells/window/eligibility as in scope.md.
- DR-PLAN: reuse stage-1/2 archives; verify every quote as substring; no new fetches except copies.
- DR-RETRIEVE: stages 1–2 (docs/API, HN, Bluesky, GitHub).
- DR-EVIDENCE: 11 quotes across 6 sources (evidence.jsonl), substring-verified by build_stage3.py.
- DR-ANALYZE: screen candidates (tracker tooling, unpriced, mixed, non-cohort) → 0 eligible.
- DR-CLAIMS: 11 factual claims (claims.jsonl), verify_claim_support pass (11/11 supported).
- DR-DRAFT: research_report.md; validate_report PASSED with 1 warning (recommended sections).
- DR-CRITIQUE: 2 cycles (critique.md).
- DR-PACKAGE: decision-record.md, handoff.md, vloop-rollup.json.
"""
Files["triangulation.md"] = """# Triangulation

- Meter shape (20% five-hour / 50% weekly / shared allowance): docs.md × tracker PRs (t3code pace tick covers Go/Plus/Teams; OpenUsage/plugin readers of the same usage endpoint) — independent agreement; docs primary.
- Per-model dollar limits: model-list API (2026-11-26 read = 2026-12-26 freshness read = 2026-12-27 stage-1 re-read, except `created` epochs). GPT-6 Luna $15 stable throughout.
- Ember 1.1 addition 2026-12-16 at $60: API `release_date` × docs region caveat × HN Dec-17 relative-price remark (corroboration only).
- Hy4.1 dispute: API name "Hy4.1 flash" + release 2026-11-30 + Bluesky rename note (2026-12-26) vs AA title "Tencent Hy4 Flash" — name/date differ, prices identical → O8, no route.
- Absence of priced single-model readings: HN (5+4 queries, 0 priced), Bluesky (3+4 queries, 0 priced), GitHub (top hits screened; 6 candidates opened, all tooling), Reddit unreachable. Convergent absence, stated with the Reddit gap.
"""
Files["critique.md"] = """# Critique (2 cycles, by hand)

Cycle 1:
- C1: Summary claimed "no cohort limit changed" — needed the three-read API comparison stated explicitly → added to triangulation and report §1.
- C2: Tracker PRs described as "measurements" in an early draft → reclassified as tooling (A) with the screen in §2.
- C3: Report draft needed Recommendations/Bibliography for validate_report → both present; PASS with 1 warning (recommended sections).

Cycle 2:
- C4: Quote check — 1 of 11 quotes initially missed (PR title vs body text); corrected to the archived body ("OpenCode Go monthly bars are missing the pace tick"), re-verified 11/11.
- C5: Hy4 cell could be read as credited to the cohort model → report §1/§3 now state the O8 dispute in every mention; cell retained under protest so the search is on record.
- Residual: Reddit/X gap declared in Limitations; no cell verdict depends on unreached venues being empty — each reached candidate was screened on its own text.
"""
Files["decision-record.md"] = """# Decision record

- DECIDE-1: No cell admitted from end-user reports. Eligible reports = 0 in all nine cells; O86 n/a everywhere.
- DECIDE-2: Propose typed Part A records in reports.json only: (a) Gemini 4 Argon limit $30→$15 adverse (non-cohort, E375); (b) Kimi K3.1 Pro limit $15→$60 benign carried over (non-cohort, E375); (c) Muse Ember 1.1 availability 2026-12-16 at $60 (cohort, benign, E378); (d) DeepSeek V4.1 Flash 1214 relabel — supersession note for the 1017 route, no transfer (O8, E375); (e) Hy4.1 flash O8 disposition — no route (alternative: E378-style route, owner decides).
- DECIDE-3: GitHub tracker candidates are corroboration of meter shape only. HN/Bluesky anecdotes ineligible (unpriced/mixed/non-cohort).
- Reopen: re-run if a single-model priced Go reading appears; published-limit routes (O198) carry the Go basis meanwhile.
"""
Files["handoff.md"] = f"""# Handoff to stage 4

- Question unchanged ({Q}).
- Stage 4 must: (1) run the HyperResearch 16-step pipeline by hand over stages 1–3 archives + fresh HN/Bluesky/Arctic-retry sweep + fresh API re-read; (2) independently re-screen tracker candidates; (3) confirm no post-2026-12-17 limit change beyond Part A; (4) keep the Reddit gap explicit if Arctic Shift is still down.
- Artifacts here: sources.jsonl (6), evidence.jsonl (11 quotes, 11/11 substring-verified), claims.jsonl (11 factual, verify pass 11/11), research_report.md (validate PASS, 1 warning), MANIFEST.tsv (copies).
- Written {NOW}.
"""
Files["vloop-rollup.json"] = """{
  "workflow": "WF-SILVER-DEEP-RESEARCH",
  "mode": "deep",
  "cycles": [
    {"cycle": 1, "findings": ["three-read API comparison made explicit", "tracker PRs reclassified as tooling", "report sections fixed"], "resolved": true},
    {"cycle": 2, "findings": ["quote correction to archived body text (11/11 verified)", "Hy4 O8 flags in every mention"], "resolved": true}
  ],
  "claims": {"total_factual": 11, "supported": 11, "unsupported": 0, "contradicted": 0},
  "validate_report": "PASSED with 1 warning (recommended sections Counterevidence Register, Claims-Evidence Table)",
  "outcome": "0 eligible reports; no cell admitted; Part A typed records proposed in reports.json"
}
"""
Files["not-reached.tsv"] = """2026-12-27\tarctic-opencode-s2.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?subreddit=opencode&after=1795737600&before=1798416000&query=OpenCode+Go&limit=100\tHTTP 500 (stage2 retry; host down as in stages 1-2 of the template lane)
2026-12-27\tlinuxdo-s2.html\thttps://linux.do/search?q=OpenCode%20Go%20GPT-6%20Luna\tHTTP 403 (stage2 retry)
 search-cli\tsearch-cli ('search' binary) not installed in this Pi session; curl fallback used (recorded in run_manifest.json)
"""
Files["queries.md"] = """# Stage 3 queries
Reuses stage 1–2 query logs (../stage1/queries.md, ../stage2/queries.md). Stage-3-specific fetches: none new beyond copying stage-1/2 archives for quote verification; triangulation is over archived copies.
"""
Files["README.md"] = """# Stage 3: Silver Bullet Deep Research (deep mode) — OpenCode Go (2026-12-27)

Skill: `silver-deep-research` (deep, default) from `/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research`, run by hand in this lane folder per brief (no sandbox outside the owned folder; working files here). search-cli absent → curl fallback recorded in `run_manifest.json`. Human checkpoints skipped (no user to ask), recorded.

Artifacts: `scope.md`, `research-plan.md`, `sources.jsonl` (6), `evidence.jsonl` (11 quotes, each verified as an exact substring of its stage-1/2 archived copy — 11/11 after one correction to the archived bytes), `claims.jsonl` (11 factual claims; `verify_claim_support.py verify`: 11 supported, 0 unsupported — JSON in `validation/verify_claim_support.json`), `research_report.md` (`validate_report.py` PASSED with 1 warning: recommended sections), `triangulation.md`, `critique.md` (2 cycles), `decision-record.md`, `handoff.md`, `vloop-rollup.json`. Archives: `archive/` (6 relied pages, byte-identical copies, hashed in `MANIFEST.tsv`).

Outcome: triangulates stages 1–2 without admitting any cell — 0 eligible reports in all nine cells; freshness: Part A records proposed (Argon adverse, Kimi benign carried over, Ember 1.1 availability, DeepSeek 1214 supersession note, Hy4.1 O8 no-route disposition), no cohort limit changed since 2026-12-17.
"""
for name, content in Files.items():
    (HERE / name).write_text(content, encoding="utf-8")
print(f"wrote {len(Files)} stage-3 support files at {NOW}")
