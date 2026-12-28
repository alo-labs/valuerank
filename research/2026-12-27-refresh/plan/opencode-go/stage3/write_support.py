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
- DR-EVIDENCE: 11 quotes across 6 sources (evidence.jsonl), verified against the archived copies by build_stage3.py (10/11 raw-exact; the 11th exact against the parsed text after JSON unescaping).
- DR-ANALYZE: screen candidates (tracker tooling, unpriced, mixed, non-cohort) → 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable).
- DR-CLAIMS: 11 factual claims (claims.jsonl), verify_claim_support pass (11 supported, 0 unsupported).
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
- C4: Quote check — 1 of 11 quotes initially missed (PR title vs body text); corrected to the archived body ("OpenCode Go monthly bars are missing the pace tick"), re-verified (overall: 10/11 raw-exact; the 11th exact against the parsed text after JSON unescaping, per README.md).
- C5: Hy4 cell could be read as credited to the cohort model → report §1/§3 now state the O8 dispute in every mention; cell retained under protest so the search is on record.
- Residual: Reddit/X gap declared in Limitations; no cell verdict depends on unreached venues being empty — each reached candidate was screened on its own text.
"""
Files["decision-record.md"] = """# Decision record

- DECIDE-1: No cell admitted from end-user reports. Eligible reports among reached venues = 0 in all nine cells; O86 n/a everywhere.
- DECIDE-2: Propose typed Part A records in reports.json only: (a) Gemini 4 Argon limit $30→$15 adverse (non-cohort, E375); (b) Kimi K3.1 Pro limit $15→$60 benign carried over (non-cohort, E375); (c) Muse Ember 1.1 availability 2026-12-16 at $60 (cohort, benign, E378); (d) DeepSeek V4.1 Flash 1214 relabel — supersession note for the 1017 route, no transfer (O8, E375); (e) Hy4.1 flash O8 disposition — no route (alternative: E378-style route, owner decides).
- DECIDE-3: GitHub tracker candidates are corroboration of meter shape only. HN/Bluesky anecdotes ineligible (unpriced/mixed/non-cohort).
- Reopen: re-run if a single-model priced Go reading appears; published-limit routes (O198) carry the Go basis meanwhile.
"""
Files["handoff.md"] = f"""# Handoff to stage 4

- Question unchanged ({Q}).
- Stage 4 must: (1) run the HyperResearch 16-step pipeline by hand over stages 1–3 archives + fresh HN/Bluesky/Arctic-retry sweep + fresh API re-read; (2) independently re-screen tracker candidates; (3) confirm no post-2026-12-17 limit change beyond Part A; (4) keep the Reddit gap explicit if Arctic Shift is still down.
- Artifacts here: sources.jsonl (6), evidence.jsonl (11 quotes, 10/11 raw-exact; the 11th exact against the parsed text after JSON unescaping, per README.md), claims.jsonl (11 factual, verify pass: 11 supported, 0 unsupported), research_report.md (validate PASS, 1 warning), MANIFEST.tsv (copies).
- Written {NOW}.
"""
Files["vloop-rollup.json"] = """{
  "workflow": "WF-SILVER-DEEP-RESEARCH",
  "mode": "deep",
  "cycles": [
    {"cycle": 1, "findings": ["three-read API comparison made explicit", "tracker PRs reclassified as tooling", "report sections fixed"], "resolved": true},
    {"cycle": 2, "findings": ["quote correction to archived body text (10/11 raw-exact overall; the 11th exact against the parsed text after JSON unescaping)", "Hy4 O8 flags in every mention"], "resolved": true}
  ],
  "claims": {"total_factual": 11, "supported": 11, "unsupported": 0, "contradicted": 0},
  "validate_report": "PASSED with 1 warning (recommended sections Counterevidence Register, Claims-Evidence Table)",
  "outcome": "0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable); no cell admitted; Part A typed records proposed in reports.json"
}
"""
Files["not-reached.tsv"] = """fetchUtc\tfile\turl\tresult
2026-12-27T07:50:13Z\tarctic-opencode-s2.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?subreddit=opencode&after=1795737600&before=1798416000&query=OpenCode+Go&limit=100\tHTTP 500 (this is the stage-2 attempt, referenced not re-run in stage 3; host down as in stages 1-2 of the template lane)
2026-12-27T07:50:15Z\tlinuxdo-s2.html\thttps://linux.do/search?q=OpenCode%20Go%20GPT-6%20Luna\tHTTP 403 (this is the stage-2 attempt, referenced not re-run in stage 3)
2026-12-27T07:50:58+00:00\tsearch-cli\t-\tsearch-cli ('search' binary) not installed in this Pi session; curl fallback used (recorded in run_manifest.json; instant = run_manifest started_at)
"""
Files["queries.md"] = """# Stage 3 queries
Reuses stage 1–2 query logs (../stage1/queries.md, ../stage2/queries.md). Stage-3-specific fetches: none new beyond copying stage-1/2 archives for quote verification; triangulation is over archived copies.
"""
Files["README.md"] = """# Stage 3: Silver Bullet Deep Research (deep mode) — OpenCode Go (2026-12-27)

Skill: `silver-deep-research` (deep, default) from `/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research`, run by hand in this lane folder per brief (no sandbox outside the owned folder; working files here). search-cli absent → curl fallback recorded in `run_manifest.json`. Human checkpoints skipped (no user to ask), recorded.

Artifacts: `scope.md`, `research-plan.md`, `sources.jsonl` (6), `evidence.jsonl` (11 quotes, verified against the stage-1/2 archived copies: **10/11 raw-exact** (exact substring of the raw archived bytes); the 11th, the Bluesky rename quote `"Hy4 flash" → "Hy4.1 flash"`, is JSON-escaped in the raw bytes (`\\"Hy4 flash\\" \\u2192 ...`) and is exact against the parsed post text, so the 11/11 count rests on that stated normalization (whitespace-collapsed parsed text of the archived JSON/HTML/markdown)), `claims.jsonl` (11 factual claims; `verify_claim_support.py verify`: 11 supported, 0 unsupported — JSON in `validation/verify_claim_support.json`), `research_report.md` (`validate_report.py` PASSED with 1 warning: recommended sections), `triangulation.md`, `critique.md` (2 cycles), `decision-record.md`, `handoff.md`, `vloop-rollup.json`. Archives: `archive/` (6 relied pages, byte-identical copies, hashed in `MANIFEST.tsv`).

Outcome: triangulates stages 1–2 without admitting any cell — 0 eligible reports in all nine cells among reached venues (Reddit/X/LINUX DO unreachable; `not-reached.tsv` re-lists the stage-2 attempts, no new ones); freshness: Part A records proposed (Argon adverse, Kimi benign carried over, Ember 1.1 availability, DeepSeek 1214 supersession note, Hy4.1 O8 no-route disposition), no cohort limit changed since 2026-12-17.
"""
Files["research_report.md"] = '# Silver Bullet Deep Research — OpenCode Go plan allowances (stage 3, deep mode)\n\n## Report Metadata\n- Workflow: WF-SILVER-DEEP-RESEARCH (FS-SILVER_DEEP_RESEARCH), mode deep, research_type default.\n- Question: OpenCode Go cohort-model allowances in window 2026-11-27..2026-12-27 (GPT-6 Luna, Muse Ember 1.1, disputed Tencent Hy4 Flash × Go / Go Plus / Go Teams) plus Part A freshness since 2026-12-17.\n- Retrieval: curl fallback (search-cli not installed); archives in stage1/stage2 of the lane folder.\n\nFigures are quoted; arithmetic is labelled **[arith]**. Window for reports: 2026-11-27..2026-12-27. Five-hour figures never convert (O80/O82); weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); a reading spanning a global reset is excluded (O112); efforts pool (O87).\n\n## Executive summary\nNo (model × Go plan) cell has any eligible in-window report, let alone two concordant ones, so no cell passes admission from end-user reports. OpenCode Go publishes per-model dollar limits instead: GPT-6 Luna $15/$60/$20 and Muse Ember 1.1 $60/$240/$65 (Go/Go Plus/Go Teams) in the model-list API [5][6], while the API row `hy4-flash` is named "Hy4.1 flash" [6] — a different name and release date from the AA cohort model "Tencent Hy4 Flash" [8], so it gets no route (O8) [11]. The meter is one shared allowance: "The **5-hour limit** is 20% of your monthly allowance." [1] and "The **weekly limit** is 50% of your monthly allowance." [2], and "Switching models draws from the same allowance." [4]. Since 2026-12-17 the only cohort-relevant changes are Ember 1.1\'s addition (2026-12-16) and the non-cohort Argon limit cut; no cohort model\'s limit changed.\n\n## 1. Plan terms\n- "The **5-hour limit** is 20% of your monthly allowance." [1]\n- "The **weekly limit** is 50% of your monthly allowance." [2]\n- "Availability is limited to regions permitted by Meta" [3] (Muse Ember 1.1 caveat).\n- "Switching models draws from the same allowance." [4]\n- The API lists `"id":"hy4-flash"` [5] named Hy4.1 flash [6] with `"monthly_usage":{"go":100` [7]; the AA cohort page is titled "Tencent Hy4 Flash" [8]. Same token prices, different version name/date — O8 dispute.\n- Tracker tooling confirms the meter shape without measuring one model: "OpenCode Go monthly bars are missing the pace tick" [9].\n- An HN observer on OpenCode Go gives only a relative-price remark: "I use OpenCode Go and a MuseCode Everyday subscription" [10] — unpriced, mixed-provider; screened out in stage 2.\n- An independent rename note records: "\\"Hy4 flash\\" → \\"Hy4.1 flash\\"" [11].\n\n## 2. End-user reports in window\n- GitHub tracker candidates (t3code #44647, OpenUsage #5, agent-orchestrator #11076, CLIProxyAPI plugin, smooth #114): readers of the usage endpoint; none ties its author\'s meter move to API dollars for one named cohort model on one named tier. Aggregator/tooling (A) — excluded.\n- jcode #2754: catalogue parsing bug, no meter reading — excluded.\n- HN 2026-12-17 comment: relative pricing + "unlimited" anecdote, two providers — excluded (unpriced, mixed).\n- Bluesky 2026-12-03: DeepSeek weekly exhaustion, unpriced, non-cohort — excluded.\nNo gauge+dollars pair for one named cohort model on one named Go tier exists in stages 1–3. Provider-published quotas (the $15/$60 limits) are terms, never measurements.\n\n## 3. Per-cell verdicts [arith where shown]\n- GPT-6 Luna × Go / Go Plus / Go Teams: 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) (O86 n/a). Published limits $15/$60/$20 stand as Part A terms.\n- Muse Ember 1.1 × Go / Go Plus / Go Teams: 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) (O86 n/a). Model added 2026-12-16; published limits $60/$240/$65.\n- Disputed Hy4.1 flash row × Go / Go Plus / Go Teams: 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable); row not credited to cohort Tencent Hy4 Flash (O8).\n\n## Introduction\nThis report answers one question for the December ValueRank refresh: what do end users measurably get, at API list prices, for the cohort models OpenCode Go serves on each Go plan, and did OpenCode Go change any limit, price, metering or availability term since 2026-12-17? It is stage 3 (Silver Bullet Deep Research, deep mode) of a four-stage search; stages 1–2 archives are the retrieval base and every quote below was checked against its archived copy (10/11 raw-exact; the 11th, the Bluesky rename quote, is JSON-escaped in the raw bytes and exact against the parsed post text, see README.md).\n\n## Methodology\nMode `deep`, research type `default`, all nine phases through DR-PACKAGE with two critique cycles (`critique.md`). search-cli was not installed, so retrieval fell back to curl against public endpoints (HN Algolia, Bluesky, OpenCode Go docs/API, GitHub), recorded in `run_manifest.json`. Quotes were verified against the stage-1/2 archived copies (10/11 raw-exact after one correction to the archived bytes; the 11th exact against the parsed text after JSON unescaping, see README.md); claims were verified with the skill\'s `verify_claim_support.py` (log in `validation/`).\n\n## Main Analysis\nSee sections 1–3 above: plan terms and the O8 dispute, in-window candidates and their screens, and per-cell verdicts.\n\n## Synthesis\nThe evidence agrees across the provider docs, the model-list API, and independent tracker tooling: OpenCode Go\'s allowance is a published per-model dollar cap on a shared meter, and end users in reached venues measured the meter\'s existence (tracker tools) but never priced one cohort model\'s share of it. The Hy4-flash naming dispute is corroborated independently (API name + Bluesky rename note vs AA title). The question reopens next window only if a single-model priced reading appears; the published limits are handled by Part A routes (O198/E375/E378), not by this search.\n\n## Limitations\nReddit was unreachable in all stages so far (Arctic Shift down); X search unavailable. A priced single-model Go reading on Reddit or X would not have been seen. GitHub search totals are large (millions); screening covered the top-ranked hits and targeted model-named queries, stated in stage 2 queries.\n\n## Recommendations\nAdmit no cell from this search. Record the typed Part A changes in reports.json (Argon adverse limit; Kimi benign limit carried over; Ember 1.1 availability; DeepSeek 1214 relabel/supersession note; Hy4.1 O8 disposition). Keep the published-limit routes as the Go basis (O198). Task stage 4 with a final Reddit/X hunt, a fresh API re-read, and independent re-screening.\n\n## Bibliography\n[1] OpenCode, Go docs (5-hour limit 20%) — https://opencode.ai/docs/console/go.md\n[2] OpenCode, Go docs (weekly limit 50%) — https://opencode.ai/docs/console/go.md\n[3] OpenCode, Go docs (Muse Ember 1.1 region caveat) — https://opencode.ai/docs/console/go.md\n[4] OpenCode, Go docs (shared allowance) — https://opencode.ai/docs/console/go.md\n[5] OpenCode, Go model-list API (hy4-flash id) — https://opencode.ai/inference/go/v1/models\n[6] OpenCode, Go model-list API (Hy4.1 flash name) — https://opencode.ai/inference/go/v1/models\n[7] OpenCode, Go model-list API (hy4-flash monthly_usage go 100) — https://opencode.ai/inference/go/v1/models\n[8] Artificial Analysis, Tencent Hy4 Flash — https://artificialanalysis.ai/models/tencent-hy4-flash\n[9] pingdotgg, t3code PR 44647 (monthly pace tick) — https://github.com/pingdotgg/t3code/pull/44647\n[10] HN comment 2026-12-17 (OpenCode Go + MuseCode use) — https://hn.algolia.com/api/v1/search_by_date?query=Hy4+flash+OpenCode+Go\n[11] Bluesky post 2026-12-26 (hy4-flash rename) — https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=Hy4.1+flash+OpenCode+Go\n'
for name, content in Files.items():
    (HERE / name).write_text(content, encoding="utf-8")
print(f"wrote {len(Files)} stage-3 support files at {NOW}")
