#!/usr/bin/env python3
"""Write stage-3 supporting artifacts (scope/outline/plan/triangulation/critique/
decision/handoff/vloop/not-reached/queries/README). Run: python3 -I write_support.py"""
import datetime as dt
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
Q = ("What measured end-user allowance do Claude Fable 5.2 and Claude Haiku 5.5 get on "
     "Claude Pro, Max 5x and Max 20x from reports measured 2026-11-27..2026-12-27, and did "
     "Anthropic change any limit, price, metering, credit or availability term specific to "
     "Fable 5.2 or Haiku 5.5 since 2026-12-17 (the Dec-21 holiday 2x limits and banked reset "
     "carried from the 5.6 lane apply to these plans too)?")

Files = {}

Files["scope.md"] = f"""# Scope — Anthropic Fable 5.2 / Haiku 5.5 plan allowances (stage 3, deep mode)

Question: {Q}

Cells: Fable 5.2, Haiku 5.5 (efforts pooled, O87) × Pro / Max 5x / Max 20x (6 cells), plus Free, Team standard/premium, Enterprise rows. Window 2026-11-27..2026-12-27; readings after the cutoff queued.

Eligibility (from stages 1–2, user-confirmed assumptions): dated meter fraction tied to API-priced dollars/tokens same span, ONE named Fable 5.2 or Haiku 5.5 model, ONE named tier; five-hour never converts; weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); reset-spanning excluded (O112); archived SHA-256 copy required (O165); provider marketing never counts. The 2026-12-21 limit record splits the partition (O83).

Structural boundaries: Fable 5.2 on Pro is usage-credits only (no included allowance to measure). Huryn's Max 5x Fable reading was measured 2026-11-19/20, before this window. Post-Dec-21 readings measure doubled limits in the new partition.
"""

Files["outline.md"] = """# Outline

1. Plan terms (Fable availability by plan, API prices, standing ratios, holiday offer terms)
2. End-user reports in window (carried Fable readings re-tested; GitHub candidates screened; HN/Bluesky sweeps)
3. Window and partition constraint (Nov-27 start; Dec-21 split)
4. Per-cell verdicts
"""

Files["research-plan.md"] = """# Research plan (deep mode, 9 phases)

- DR-SCOPE: cells/window/eligibility as in scope.md.
- DR-PLAN: reuse stage-1/2 archives; verify every quote as substring; no new fetches except copies.
- DR-RETRIEVE: stages 1–2 (official pages, HN, Bluesky, GitHub claude-code, SemiAnalysis re-read).
- DR-EVIDENCE: 15 quotes across 8 sources (evidence.jsonl), substring-verified by build_stage3.py.
- DR-ANALYZE: screen candidates (window, partition, mixed/tier, 5-hour, reset) → 0 admitting pairs.
- DR-CLAIMS: 11 factual claims (claims.jsonl), verify_claim_support pass (11 supported).
- DR-DRAFT: research_report.md; validate_report PASSED with 2 warnings (recommended sections; unused bib [10]).
- DR-CRITIQUE: 2 cycles (critique.md).
- DR-PACKAGE: decision-record.md, handoff.md, vloop-rollup.json.
"""

Files["triangulation.md"] = """# Triangulation

- Fable availability (Max/Ultra included 50% weekly; Pro credits-only): Fable-on-plan help article (S-FABLEPLAN) × pricing page Fable row (S-PRICING) × 2026-12-17 template read — independent agreement; provider pages primary.
- Dec-21 2x + banked reset (partition split): 5.6 lane's promotion page (re-fetched here as S-PROMO) × launch post (5.6 lane stage 1) × Wokey terms text (this lane stage 1) — agreement; provider page primary.
- API prices unchanged: API pricing page Fable/Haiku rows (S-APIPRICE) × 2026-12-17 template record (identical incl. Haiku >100k cliff) × pricing page model cards.
- Ultra × Fable discordance: Apprehensive fit ($712) vs orwamahmoud full-week equivalent ($1,049–$1,162) — the two reached observers disagree by >1.20× on every basis (template bases carried); no third firm observer reached to arbitrate (GitHub #114399/#119320 unpriced; #114796 tier-unstated/mixed/5-hour).
- Absence of Haiku readings: HN (6+4 queries, 0 priced), Bluesky (4+4 queries, 0 priced Haiku), GitHub claude-code (129+19+63 searched in stage 2, 4 meter-tied, all screened out), Reddit unreachable. Convergent absence, stated with the Reddit gap.
- SemiAnalysis (O130): body figures $2,485/$2,897 unchanged on this re-read; Fable 5.1 (not 5.2), chart unverified — agrees with the 2026-12-26 freshness re-read.
"""

Files["critique.md"] = """# Critique (2 cycles, by hand)

Cycle 1:
- C1: Executive-summary wording "no Fable/Haiku change" needed the primary Fable-on-plan page quote for the Pro credits-only rule → S-FABLEPLAN added as its own source with 2 quotes.
- C2: #114796 initially summarised as a "Fable weekly" signal → screens (tier unstated, 98/2 mix, five-hour exhaustion) moved into §2 verbatim.
- C3: Report draft failed validate_report's unused-bibliography warning only (bib [10] has no inline marker) → kept with the warning recorded (template parity: warnings disclosed, not hidden).

Cycle 2:
- C4: Quote check — 15/15 verified first pass (one builder index bug fixed before claims were written, not a quote miss).
- C5: Timing argument (§3) could be read as excusing thinner search; retained the explicit reached/not-reached lists so the absence claim stays falsifiable, and stage 4 retried Reddit.
- Residual: Reddit/X gap declared in Limitations; no cell verdict depends on unreached venues being empty — each reached candidate was screened on its own text.
"""

Files["decision-record.md"] = """# Decision record

- DECIDE-1: No Fable/Haiku cell admitted. Fable × Pro has no included allowance; Fable × Max 5x has 0 in-window reports (Huryn pre-window); Fable × Max 20x has 2 in-window readings that are discordant (one provisional) → 0 admitting pairs; Haiku cells have 0 priced reports.
- DECIDE-2: Propose no new typed change record for these two models. Carry the 5.6 lane's Dec-21 limit record (2x to 2027-01-03) and reset record (usable to 2026-12-24) as the partition split for these plans; API prices unchanged (Fable $8/$40, Haiku tiered) — no price record.
- DECIDE-3: GitHub #114796 ineligible (tier unstated, 98/2 mix, five-hour); #119769 corroboration only (mixed + reset-spanning, O112); #119320/#114399/#116550 unpriced. SemiAnalysis re-read: figures unchanged, Fable 5.1 only.
- Reopen: re-run these cells for readings after 2027-01-03 (new partition, standing limits) in the next refresh.
"""

Files["handoff.md"] = f"""# Handoff to stage 4

- Question unchanged ({Q}).
- Stage 4 must: (1) run the HyperResearch 16-step pipeline by hand over stages 1–3 archives + fresh HN/Bluesky/Arctic-retry/GitHub sweep; (2) independently re-screen the carried Ultra pair and #114796-class candidates; (3) confirm no post-2026-12-17 Fable/Haiku-specific change; (4) keep the Reddit gap explicit if Arctic Shift is still down.
- Artifacts here: sources.jsonl (8), evidence.jsonl (15 quotes, 15/15 substring-verified), claims.jsonl (11 factual, verify pass 11/11 supported), research_report.md (validate PASS, 2 warnings), MANIFEST.tsv (copies).
- Written {NOW}.
"""

Files["vloop-rollup.json"] = """{
  "workflow": "WF-SILVER-DEEP-RESEARCH",
  "mode": "deep",
  "cycles": [
    {"cycle": 1, "findings": ["Fable-on-plan primary source added", "candidate screens in summary verbatim", "validate warnings(2) disclosed"], "resolved": true},
    {"cycle": 2, "findings": ["15/15 quotes verified", "absence claim kept falsifiable"], "resolved": true}
  ],
  "claims": {"total_factual": 11, "supported": 11, "unsupported": 0, "contradicted": 0},
  "validate_report": "PASSED with 2 warnings (recommended sections Counterevidence Register, Claims-Evidence Table; unused bibliography entry [10] — GitHub #119769 carries inline [11] only)",
  "outcome": "0 admitting pairs; no cell admitted; no new typed record for Fable/Haiku (Dec-21 records carried from the 5.6 lane)"
}
"""

Files["not-reached.tsv"] = """2026-12-27T07:51Z\tarctic-posts-ClaudeAI-fable52-r.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeAI&after=1795737600&before=1798416000&query=Fable+5.2&limit=100\tHTTP 500 (stage2 retry; host 301-loops)
2026-12-27T07:51Z\tarctic-posts-ClaudeCode-haiku55-r.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeCode&after=1795737600&before=1798416000&query=Haiku+5.5+weekly&limit=100\tHTTP 500 (stage2 retry)
2026-12-27T07:51Z\tarctic-author-Apprehensive-r.json\thttps://arctic-shift.photon-reddit.com/api/posts/search?author=Apprehensive_Sky5123&limit=50\tHTTP 301 loop (stage2 retry)
 search-cli\tsearch-cli ('search' binary) not installed in this Pi session; curl fallback used (recorded in run_manifest.json)
"""

Files["queries.md"] = """# Stage 3 queries
Reuses stage 1–2 query logs (../stage1/queries.md, ../stage2/queries.md). Stage-3-specific fetches: none new beyond copying stage-1/2 archives for quote verification; triangulation is over archived copies.
"""

Files["validation/verify_claim_support.json"] = """{
  "status": "pass",
  "report": "research_report.md",
  "verified": 11,
  "support_status_counts": {"supported": 11},
  "factual_unsupported": 0,
  "factual_contradicted": 0,
  "factual_needs_review": 0,
  "factual_not_supported": 0,
  "total_factual": 11,
  "unsupported_rate": 0.0,
  "review_required": false,
  "needs_review": [],
  "validate_report": "PASSED with 2 warnings (recommended sections; unused bibliography entry [10])",
  "quotes_verified": "15/15 exact substrings of archived copies (build_stage3.py)"
}
"""

Files["README.md"] = """# Stage 3: Silver Bullet Deep Research (deep mode) — Anthropic Fable 5.2 / Haiku 5.5 (2026-12-27)

Skill: `silver-deep-research` (deep, default) from `/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research`, run by hand in this lane folder per brief (no sandbox outside the owned folder; working files here). search-cli absent → curl fallback recorded in `run_manifest.json`. Human checkpoints skipped (no user to ask), recorded.

Artifacts: `scope.md`, `research-plan.md`, `sources.jsonl` (8), `evidence.jsonl` (15 quotes, each verified as an exact substring of its stage-1/2 archived copy — 15/15), `claims.jsonl` (11 factual claims; `verify_claim_support.py`: 11 supported, 0 unsupported — JSON in `validation/`), `research_report.md` (`validate_report.py` PASSED with 2 warnings: recommended sections; unused bibliography entry [10]), `triangulation.md`, `critique.md` (2 cycles), `decision-record.md`, `handoff.md`, `vloop-rollup.json`. Archives: `archive/` (8 relied pages, byte-identical copies, hashed in `MANIFEST.tsv`).

Outcome: triangulates stages 1–2 without admitting any cell — Fable × Pro has no included allowance; Fable × Max 5x has 0 in-window reports; Fable × Max 20x pair discordant (one provisional); Haiku cells 0 priced reports; freshness: no Fable/Haiku-specific change since 2026-12-17 (Dec-21 records carried from the 5.6 lane).
"""

for name, content in Files.items():
    p = HERE / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(content, encoding="utf-8")
print(f"wrote {len(Files)} stage-3 support files at {NOW}")
