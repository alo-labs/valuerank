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
RUN = VAULT / "research" / "runs" / "plan-allowance-anthropic56-6c54be"
TAG = "plan-allowance-anthropic56-6c54be"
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
     "Claude pricing page: Pro $20, Max 5x $100 (5x Pro every 5h/week), Ultra $200 (10x/week), Team/Enterprise rows; Opus 5.6 $4/$20, Sonnet 5.6 $2/$10 listed."),
    ("pricing-claude-platform-docs", "stage1/archive/anthropic-api-pricing.html",
     "API pricing: Opus 5.6 input $4 / output $20 / 5m write $5 / 1h write $8 / read $0.20 per MTok; Sonnet 5.6 $2/$10/$2.50/$4/$0.10; identical to 5.5 rows."),
    ("introducing-claude-opus-56-and-sonnet-56", "stage1/archive/anthropic-news-opus56-probe1.html",
     "Launch post 2026-12-21: same prices; 2x holiday limits to Jan 3; banked reset to Dec 24; both models on all paid plans; Sonnet 5.6 Free default."),
    ("holiday-2026-usage-promotion-claude-help-center", "stage2/archive/anthropic-holiday-promo-19096155.html",
     "Promotion terms: 2026-12-21 11am PT to 2027-01-03 4pm PT usage counts half toward 5-hour and weekly limits on Pro/Max/Ultra/Team/seat-Enterprise; one reset by Dec 24 11:59pm PT for pre-Dec-21 accounts."),
    ("github-119769-mixed-model-measurement", "stage2/archive/gh-cc-issue-119769.json",
     "pruthvi-itribe #119769: Ultra weekly-meter measurement valued at list prices, mixed Opus 5.5/5.6+Fable+Sonnet/Haiku; free reset used Dec 22 in-span -> O112 excluded, mixed-model."),
    ("github-119994-stale-meter", "stage2/archive/gh-cc-issue-119994.json",
     "Adzvokatix #119994: stale Ultra meter percentages after Max->Ultra upgrade; free holiday reset used; no dollars/tokens."),
    ("github-119229-meter-anomaly", "stage2/archive/gh-cc-issue-119229.json",
     "sangelji #119229: Ultra meter stuck 59-60% on 2026-12-21 after reset; priced transcript method but 5.6 split unstated."),
    ("bluesky-fur1os-reset-note", "stage1/archive/bsky-0.json",
     "fur1os (Bluesky 2026-12-22): 70% of weekly limit with free reset unused; corroborates reset existence; unpriced."),
    ("wokey-claude-usage-limits-crosscheck", "stage1/archive/wokey-claude-usage-limits.html",
     "Wokey tracker (aggregator): weekly API-$ medians by plan, model-mixed, pre-5.6 figures; text confirms Dec-21 2x/reset terms. Cross-check only."),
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
     "Fresh HN Algolia sweep (stage 4): 'Opus 5.6 weekly limit dollars' 0 hits; 'Sonnet 5.6 Max weekly tokens' 0; 'Claude Pro Opus 5.6 usage' 0. No priced observer."),
    ("stage4-fresh-bluesky-sweep", "stage4/archive/bsky-s4.json",
     "Fresh Bluesky sweep (stage 4): 'Opus 5.6 weekly limit percent dollars' 0 posts. Arctic Shift retry HTTP 500 (logged, not-reached.tsv)."),
    ("holiday-promo-fresh-reread", "stage4/archive/anthropic-holiday-promo-fresh.html",
     "Fresh re-read of the Holiday 2026 promotion article in stage 4: terms unchanged (2x to 2027-01-03 16:00 PT; reset by 2026-12-24 23:59 PT)."),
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
        "focus": "Provider-stated terms: prices, availability, holiday offer",
        "sources": ["plans-pricing-claude-by-anthropic", "pricing-claude-platform-docs",
                    "introducing-claude-opus-56-and-sonnet-56", "holiday-2026-usage-promotion-claude-help-center"],
        "finding": "Both 5.6 models on all paid plans incl. Pro; Sonnet 5.6 Free default; API prices unchanged; temporary 2x to 2027-01-03 + banked reset to 2026-12-24. No standing change since 2026-12-17."
    },
    "locus_enduser_measurements": {
        "focus": "End-user meter-tied measurements for one named 5.6 model on one named tier",
        "sources": ["github-119769-mixed-model-measurement", "github-119994-stale-meter",
                    "github-119229-meter-anomaly", "bluesky-fur1os-reset-note",
                    "stage4-fresh-hn-sweeps", "stage4-fresh-bluesky-sweep"],
        "finding": "0 eligible: #119769 mixed+reset-spanning (O112), #119994 unpriced, #119229 broken meter/split unstated; fresh sweeps 0 hits."
    },
    "locus_aggregators": {
        "focus": "Tracker medians (cross-check only, never observer reports)",
        "sources": ["wokey-claude-usage-limits-crosscheck"],
        "finding": "Wokey confirms offer terms; its $-medians are model-mixed and pre-5.6, so no cell value can be read from it."
    },
}
(RUN / "loci.json").write_text(json.dumps(loci, indent=2) + "\n", encoding="utf-8")

graph = [
    {"pair": ["locus_official_terms", "locus_enduser_measurements"], "relation": "tension",
     "note": "Provider says usage counts half during the offer; #119769 measures 22% actual vs 14% predicted at half-count and #119229 reports a stuck meter. Mechanics disputed; magnitudes unusable for cells (mixed-model)."},
    {"pair": ["locus_official_terms", "locus_aggregators"], "relation": "agreement",
     "note": "Wokey restates the Dec-21 2x/reset terms identically; aggregator figures themselves excluded."},
    {"pair": ["locus_enduser_measurements", "locus_aggregators"], "relation": "agreement-by-absence",
     "note": "No single-model priced reading in reached end-user venues; tracker medians are mixed-model by construction."},
]
(RUN / "temp" / "contradiction-graph.md").write_text(
    "# Contradiction graph\n\n" + "\n".join(
        f"- **{g['pair'][0]} × {g['pair'][1]}** ({g['relation']}): {g['note']}" for g in graph) + "\n",
    encoding="utf-8")

digest = """# Evidence digest (steps 8-9, by hand)

## Claims carried into drafting (each wikilinked to its vault note)
1. Launch 2026-12-21; API prices unchanged (Opus 5.6 $4/$20, Sonnet 5.6 $2/$10) [[introducing-claude-opus-56-and-sonnet-56]] [[pricing-claude-platform-docs]].
2. Temporary 2x limits 2026-12-21..2027-01-03 16:00 PT on Pro/Max/Ultra/Team/seat-Enterprise [[introducing-claude-opus-56-and-sonnet-56]] [[holiday-2026-usage-promotion-claude-help-center]].
3. One banked reset usable to 2026-12-24 23:59 PT for pre-Dec-21 accounts (same notes).
4. Both models available on all paid plans incl. Pro; Sonnet 5.6 is the Free default (launch post).
5. Standing ratios unchanged: Max 5x Pro usage every 5h/week; Ultra 10x/week; Pro $20, Max $100, Ultra $200 [[plans-pricing-claude-by-anthropic]].
6. Only priced meter-tied measurement (#119769) is mixed-model and reset-spanning → O112-excluded, corroboration only [[github-119769-mixed-model-measurement]].
7. #119994 (unpriced %) and #119229 (broken meter) ineligible [[github-119994-stale-meter]] [[github-119229-meter-anomaly]].
8. Fresh stage-4 HN/Bluesky sweeps: 0 priced hits; Arctic Shift still down [[stage4-fresh-hn-sweeps]] [[stage4-fresh-bluesky-sweep]].
9. Wokey confirms offer terms; aggregator excluded as observer [[wokey-claude-usage-limits-crosscheck]].

## Coverage gaps (declared, not hidden)
- Reddit (Arctic Shift HTTP 500/301 stages 1, 2 and 4); X search unavailable; LINUX DO 403 (stage 1). A Dec-21–27 single-model priced Reddit/X reading would have been missed; every reached candidate was screened on its own text.
- Corpus is thin by cardinality rule (≤15 primary fetches): 9 imported + 3 fresh-sweep notes. The 55–80 source target for full tier was NOT met by padding.
"""
(RUN / "temp" / "evidence-digest.md").write_text(digest, encoding="utf-8")
(RUN / "temp" / "coverage-gaps.md").write_text(digest.split("## Coverage gaps")[1], encoding="utf-8")
print(f"notes created: {len(created)}; loci/graph/digest written; MANIFEST updated")
for n in created:
    print(" -", n)
