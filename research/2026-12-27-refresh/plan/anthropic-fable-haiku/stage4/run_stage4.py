#!/usr/bin/env python3
"""Stage 4 steps 2.8-9 by hand: import stage1/2 primary evidence byte-identical into
the vault as tagged notes; write notes for the fresh sweep; build loci + contradiction
graph + evidence digest. Vault lives in stage4/hr-vault (owned folder).
Run: python3 -I run_stage4.py  (inside stage4/)
"""
import datetime as dt
import hashlib
import json
import pathlib
import re
import shutil
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
LANE = HERE.parent
VAULT = HERE / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-anthropic-fable-haiku-334a6a"
TAG = "plan-allowance-anthropic-fable-haiku-334a6a"
HR = "/Users/shafqat/projects/valuerank-ember11/e3-anthropic/hr-venv/bin/hyperresearch"
NOTES = VAULT / "research" / "notes"
NOTES.mkdir(parents=True, exist_ok=True)
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]

def note(title, fm_extra, body):
    name = slug(title) + ".md"
    path = NOTES / name
    fm = ["---", f"title: {title}", f"tags: [{TAG}]", f"created: {NOW}"] + fm_extra + ["---", ""]
    path.write_text("\n".join(fm) + body + "\n", encoding="utf-8")
    return name

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

# --- import byte-identical primary evidence as vault notes + stage4/archive copies ---
imports = [
    ("plans-pricing-claude-by-anthropic", "stage1/archive/claude-pricing.html",
     "Claude pricing page: Pro $20 (Fable usage credits, no included Fable), Max 5x $100 (5x Pro every 5h/week; Fable included up to half weekly), Ultra $200 (10x/week; Fable 50%), Team/Enterprise rows; Haiku Yes on Free/Pro/Max/Ultra."),
    ("pricing-claude-platform-docs", "stage1/archive/anthropic-api-pricing.html",
     "API pricing: Fable 5.2 input $8 / output $40 / 5m write $10 / 1h write $16 / read $0.20 per MTok; Haiku 5.5 input $0.10 (<=100k) / $0.50 (>100k), output $0.50 / $2.50, read $0.01/$0.05. Identical to the 2026-12-17 record."),
    ("claude-fable-models-on-your-plan", "stage1/archive/anthropic-fable-on-plan.html",
     "Fable-on-plan article: Max/Ultra + premium seats include Fable up to 50% of weekly limits; Pro + standard seats: Fable models aren't included, usage credits only. Unchanged since 2026-12-17."),
    ("holiday-2026-usage-promotion-claude-help-center", "stage1/archive/anthropic-holiday-promo-19096155.html",
     "Promotion terms (carried from the 5.6 lane, re-fetched here): 2026-12-21 11am PT to 2027-01-03 4pm PT usage counts half toward 5-hour and weekly limits on Pro/Max/Ultra/Team/seat-Enterprise; one reset by Dec 24 11:59pm PT for pre-Dec-21 accounts. Partition split (O83)."),
    ("github-114796-max-fable-session", "stage2/archive/gh-cc-issue-114796.json",
     "GitHub #114796: Claude Max (tier unstated) session, Model Fable 5.2 (98%) + Haiku (2%), estimated API cost $81.86; meter: five-hour 100%, weekly all-models 15%, weekly Fable 28%. Screened out: T/M/5H."),
    ("github-119769-mixed-model-measurement", "stage2/archive/gh-cc-issue-119769.json",
     "pruthvi-itribe #119769: Ultra weekly-meter measurement valued at list prices, mixed Opus 5.5/5.6 + Fable 5.2 ($125 pre-promo / $204 promo / $155 post-reset) + Sonnet/Haiku; free reset used Dec 22 in-span -> O112 excluded, mixed-model; meter % given for the mixed total only."),
    ("github-119320-runaway-fable", "stage2/archive/gh-cc-issue-119320.json",
     "GitHub #119320: ~98-99% of weekly Fable allowance exhausted in 48 minutes by 47 Fable 5.2 subagents (2026-12-18); 775.5M cumulative input tokens incl. cache, explicitly not a billable estimate; tier unstated. Unpriced."),
    ("github-114399-ultra-fable-exhaustion", "stage2/archive/gh-cc-issue-114399.json",
     "GitHub #114399: Ultra Fable weekly limit hit 100% in a day (51% of all-models weekly), 2026-12-05/06. No dollars/tokens priced; corroborates the 50% cap shape only."),
    ("bluesky-orwamahmoud-fable-thread", "stage1/archive/bsky-0.json",
     "orwamahmoud (Bluesky 2026-12-13): entire weekly Fable allowance (50% of $200/month plan) used overnight; 1.43B Fable 5.2 tokens ~= $563.43 at API rates. Tier inferred from price -> provisional. Carried candidate (full-week equivalent $1,049-$1,162)."),
    ("wokey-claude-usage-limits-crosscheck", "stage1/archive/wokey-claude-usage-limits.html",
     "Wokey tracker (aggregator): weekly API-$ medians by plan, model-mixed; text confirms Dec-21 2x/reset terms. Cross-check only, never an observer report."),
]
created = []
for title, rel, summary in imports:
    src = LANE / rel
    dst = HERE / "archive" / src.name
    if not dst.exists():
        shutil.copyfile(src, dst)
    n = note(title.replace("-", " ").title(),
             [f"source_file: {rel}", f"source_sha256: {sha(src)}"],
             f"# {title}\n\n{summary}\n\nArchived copy: `{rel}` (SHA-256 `{sha(src)}`, stage4/archive/{src.name}).\n")
    created.append(n)

# fresh sweep notes (raw JSON stays in stage4/archive/, hashed in MANIFEST.tsv)
fresh = [
    ("stage4-fresh-hn-sweeps", "stage4/archive/hn-s4-0.json",
     "Fresh HN Algolia sweep (stage 4): 'Fable 5.2 weekly limit dollars' 0 hits; 'Haiku 5.5 Max weekly tokens' 0; 'Claude Pro Fable 5.2 usage' 1 noise hit (story-thread comment, no measurement). No priced observer."),
    ("stage4-fresh-bluesky-sweep", "stage4/archive/bsky-s4.json",
     "Fresh Bluesky sweep (stage 4): 'Fable 5.2 weekly limit percent dollars' 0 posts. Arctic Shift retry HTTP 301 loop (logged, not-reached.tsv)."),
    ("fable-on-plan-fresh-reread", "stage4/archive/anthropic-fable-on-plan-fresh.html",
     "Fresh re-read of the Fable-on-plan article in stage 4: terms unchanged (Max/Ultra included 50% weekly; Pro credits only)."),
]
for title, rel, summary in fresh:
    src = LANE / rel
    n = note(title.replace("-", " ").title(),
             [f"source_file: {rel}", f"source_sha256: {sha(src)}"],
             f"# {title}\n\n{summary}\n")
    created.append(n)

# append MANIFEST rows for the imported copies (fresh-sweep rows already appended by fetch_stage4.py)
man = HERE / "MANIFEST.tsv"
rows = man.read_text(encoding="utf-8")
have = set(r.split("\t")[0] for r in rows.splitlines()[1:] if r.strip())
with man.open("a", encoding="utf-8") as f:
    for _, rel, _ in imports:
        src = LANE / rel
        if src.name not in have:
            f.write(f"{src.name}\t{rel} (byte-identical import from stages 1-2)\t{NOW}\t{sha(src)}\t{src.stat().st_size}\t200\n")
            have.add(src.name)
    # vault notes themselves (template stage4 hashed notes too)
    for n in created:
        p = NOTES / n
        f.write(f"notes/{n}\tresearch/notes/{n} (vault note {TAG})\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n")

# sync vault DB so notes are indexed/tagged for verify
subprocess.run([HR, "sync"], cwd=str(VAULT), capture_output=True, text=True, timeout=120)

# --- loci + contradiction graph + evidence digest (steps 3-9, by hand) ---
loci = {
    "locus_official_terms": {
        "focus": "Provider-stated terms: Fable/Haiku availability, prices, holiday offer",
        "sources": ["plans-pricing-claude-by-anthropic", "pricing-claude-platform-docs",
                    "claude-fable-models-on-your-plan", "holiday-2026-usage-promotion-claude-help-center"],
        "finding": "Fable included up to 50% weekly on Max/Ultra/premium seats; Pro = credits only (no included allowance); Haiku included on all listed plans. API prices unchanged since 2026-12-17. Dec-21 2x + banked reset are plan-wide (typed by the 5.6 lane), splitting the partition."
    },
    "locus_enduser_measurements": {
        "focus": "End-user meter-tied measurements for one named Fable 5.2/Haiku 5.5 model on one named tier",
        "sources": ["github-114796-max-fable-session", "github-119769-mixed-model-measurement",
                    "github-119320-runaway-fable", "github-114399-ultra-fable-exhaustion",
                    "bluesky-orwamahmoud-fable-thread", "stage4-fresh-hn-sweeps", "stage4-fresh-bluesky-sweep"],
        "finding": "0 admitting pairs: carried Ultra pair discordant (one provisional); #114796 T/M/5H; #119769 mixed+reset (O112); #119320/#114399 unpriced; fresh sweeps 0 priced hits."
    },
    "locus_aggregators": {
        "focus": "Tracker medians (cross-check only, never observer reports)",
        "sources": ["wokey-claude-usage-limits-crosscheck"],
        "finding": "Wokey confirms offer terms; its $-medians are model-mixed, so no cell value can be read from it."
    },
}
(RUN / "loci.json").write_text(json.dumps(loci, indent=2) + "\n", encoding="utf-8")

graph = [
    {"pair": ["locus_official_terms", "locus_enduser_measurements"], "relation": "tension",
     "note": "Provider half-count mechanics during the offer vs #119769's mixed measurement (22% actual vs 14% predicted) and #119320's subagent blow-out (preference for autonomous spawning, metered normally). Magnitudes unusable for cells (mixed/unpriced)."},
    {"pair": ["locus_official_terms", "locus_aggregators"], "relation": "agreement",
     "note": "Wokey restates the Dec-21 2x/reset terms identically; aggregator figures themselves excluded."},
    {"pair": ["locus_enduser_measurements", "locus_aggregators"], "relation": "agreement-by-absence",
     "note": "No single-model priced reading in reached end-user venues beyond the carried pair; tracker medians are mixed-model by construction."},
    {"pair": ["apprehensive-fit", "orwamahmoud-post"], "relation": "contradiction",
     "note": "Apprehensive $712/week vs orwamahmoud full-week equivalent $1,049-$1,162: discordant under O86 on every basis (template/tested again stage 2). Neither arbitrated by a third firm observer."},
]
(RUN / "temp" / "contradiction-graph.md").write_text(
    "# Contradiction graph\n\n" + "\n".join(
        f"- **{g['pair'][0]} × {g['pair'][1]}** ({g['relation']}): {g['note']}" for g in graph) + "\n",
    encoding="utf-8")

digest = """# Evidence digest (steps 8-9, by hand)

## Claims carried into drafting (each wikilinked to its vault note)
1. Fable included up to 50% of weekly limits on Max/Ultra/premium seats; Pro + standard seats run Fable on usage credits only [[claude-fable-models-on-your-plan]] [[plans-pricing-claude-by-anthropic]].
2. API prices unchanged since 2026-12-17: Fable 5.2 $8/$40 (5m $10, 1h $16, read $0.20); Haiku 5.5 tiered $0.10/$0.50 input, $0.50/$2.50 output per MTok [[pricing-claude-platform-docs]].
3. Temporary 2x limits 2026-12-21..2027-01-03 16:00 PT on Pro/Max/Ultra/Team/seat-Enterprise — plan-wide, typed by the 5.6 lane; partition split for these cells [[holiday-2026-usage-promotion-claude-help-center]].
4. One banked reset usable to 2026-12-24 23:59 PT for pre-Dec-21 accounts (same note). Readings using it in-span are O112-excluded.
5. Standing ratios unchanged: Max 5x Pro usage every 5h/week; Ultra 10x/week; Pro $20, Max $100, Ultra $200 [[plans-pricing-claude-by-anthropic]].
6. Carried Ultra pair discordant: Apprehensive $712 vs orwamahmoud $1,049-$1,162 full-week equivalent (1,049.09 > 1.20 x 712 = 854.40); one provisional [[bluesky-orwamahmoud-fable-thread]].
7. Huryn Max 5x Fable ($2,560-$2,900 month) measured 2026-11-19/20 — before this window (template lane); pre-split partition.
8. #114796 screened out (tier unstated, 98/2 mix, five-hour 100%): $81.86 with weekly 15% / Fable-weekly 28% snapshot [[github-114796-max-fable-session]].
9. #119769 mixed-model + reset-spanning -> O112-excluded; Fable column cannot be split [[github-119769-mixed-model-measurement]].
10. #119320/#114399 unpriced exhaustion anecdotes; fresh stage-4 HN/Bluesky sweeps 0 priced hits [[github-119320-runaway-fable]] [[github-114399-ultra-fable-exhaustion]] [[stage4-fresh-hn-sweeps]] [[stage4-fresh-bluesky-sweep]].
11. No priced Haiku 5.5 reading in any reached venue (HN/Bluesky/GitHub sweeps stages 1-2 + fresh stage-4 sweep).
12. Wokey confirms offer terms; aggregator excluded as observer [[wokey-claude-usage-limits-crosscheck]].

## Coverage gaps (declared, not hidden)
- Reddit (Arctic Shift HTTP 500/301 stages 1, 2 and 4); X search unavailable; LINUX DO 403 (stage 1). A pre-Dec-21 priced Haiku reading or a second firm Fable observer on Reddit/X would have been missed; every reached candidate was screened on its own text.
- Corpus is thin by cardinality rule (<=15 primary fetches): 10 imported + 3 fresh-sweep notes. The 55-80 source target for full tier was NOT met by padding.
"""
(RUN / "temp" / "evidence-digest.md").write_text(digest, encoding="utf-8")
(RUN / "temp" / "coverage-gaps.md").write_text(digest.split("## Coverage gaps")[1], encoding="utf-8")
print(f"notes created: {len(created)}; loci/graph/digest written; MANIFEST updated")
for n in created:
    print(" -", n)
