#!/usr/bin/env python3
"""Stage 3 (Silver Bullet deep mode, by hand): build sources/evidence/claims from
stage1/2 archived copies, verify quotes as substrings, run claim verification.

Writes into this folder only: sources.jsonl, evidence.jsonl, claims.jsonl,
research_report.md, run_manifest.json, vloop-rollup.json, scope.md, outline.md,
research-plan.md, triangulation.md, critique.md, decision-record.md, handoff.md,
MANIFEST.tsv, validation/ logs. Copies relied pages into archive/ (byte-identical).
Run: python3 -I build_stage3.py  (inside stage3/)
"""
import datetime as dt
import hashlib
import json
import pathlib
import re
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
LANE = HERE.parent
SKILL_SCRIPTS = pathlib.Path("/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research/scripts")
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
QUESTION = ("What measured end-user allowance do Claude Fable 5.2 and Claude Haiku 5.5 get on "
            "Claude Pro, Max 5x and Max 20x from reports measured 2026-11-27..2026-12-27, and did "
            "Anthropic change any limit, price, metering, credit or availability term specific to "
            "Fable 5.2 or Haiku 5.5 since 2026-12-17 (the Dec-21 holiday 2x limits and banked reset "
            "carried from the 5.6 lane apply to these plans too)?")

def norm(s):
    return re.sub(r"\s+", " ", s)

def strip_html(raw):
    s = raw.decode("utf-8", errors="replace")
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    import html as h
    return norm(h.unescape(s))

# source_id -> (locator url, title, archived file rel to lane, kind)
SOURCES = {
    "S-FABLEPLAN": ("https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan",
                "Claude Fable models on your plan: Max/Ultra included up to 50% of weekly; Pro credits only",
                "stage1/archive/anthropic-fable-on-plan.html", "html"),
    "S-PROMO": ("https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion",
               "Holiday 2026 usage promotion terms (2x to Jan 3, reset by Dec 24) — partition split",
               "stage1/archive/anthropic-holiday-promo-19096155.html", "html"),
    "S-PRICING": ("https://claude.com/pricing",
                 "Anthropic Claude pricing page (Pro $20, Max $100 5x, Ultra $200 10x; Fable 50% rows; Team/Enterprise)",
                 "stage1/archive/claude-pricing.html", "html"),
    "S-APIPRICE": ("https://platform.claude.com/docs/en/about-claude/pricing",
                  "Anthropic API pricing (Fable 5.2 $8/$40; Haiku 5.5 tiered $0.10/$0.50 input, $0.50/$2.50 output)",
                  "stage1/archive/anthropic-api-pricing.html", "html"),
    "S-GH114796": ("https://github.com/anthropics/claude-code/issues/114796",
                   "GitHub issue 114796: Max session, Fable 5.2 (98%) + Haiku (2%), $81.86, 5-hour 100% (screened out)",
                   "stage2/archive/gh-cc-issue-114796.json", "json-body"),
    "S-GH119769": ("https://github.com/anthropics/claude-code/issues/119769",
                   "GitHub issue 119769: weekly-meter measurement, mixed models, reset used (pruthvi-itribe) — Fable column screened",
                   "stage2/archive/gh-cc-issue-119769.json", "json-body"),
    "S-BSKY-FABLE": ("https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=Fable+5.2+weekly+limit",
                    "Bluesky search: orwamahmoud's weekly Fable allowance post (2026-12-13, provisional tier)",
                    "stage1/archive/bsky-0.json", "json-texts"),
    "S-SEMI": ("https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x",
               "SemiAnalysis subscription article (O130 re-read 2026-12-27): $2,485 Fable 5.1, chart unverified",
               "stage2/archive/semianalysis-anthropic-subscriptions.html", "html"),
}

# evidence quotes (must be exact substrings of the stripped/normalised archived copy)
EVIDENCE = [
    ("S-FABLEPLAN", "Fable models are included as a standard part of your plan. You can use up to 50% of your weekly usage limits on Fable models at no extra cost."),
    ("S-FABLEPLAN", "Fable models aren’t included in your plan's usage limits. You can use them with usage credits"),
    ("S-PROMO", "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans."),
    ("S-PROMO", "During the offer, what you use counts half as much toward your five-hour and weekly limits."),
    ("S-PRICING", "Fable included, up to half your weekly limit"),
    ("S-PRICING", "5x Pro usage every 5 hours and every week"),
    ("S-PRICING", "10x Pro usage every week"),
    ("S-APIPRICE", "Claude Fable 5.2 For demanding reasoning and long-horizon agentic work $8 / MTok $40 / MTok $10 / MTok $16 / MTok $0.20 / MTok"),
    ("S-APIPRICE", "Claude Haiku 5.5 For high-volume, latency-sensitive tasks such as classification, extraction, and routing $0.10 / MTok for prompts up to 100,000 tokens $0.50 / MTok"),
    ("S-GH114796", "- Five-hour limit: 100%"),
    ("S-GH114796", "- Weekly limit (all models): 15%"),
    ("S-GH114796", "- Weekly Fable limit: 28%"),
    ("S-GH114796", "Model: Fable 5.2 (98%), Haiku (2%)"),
    ("S-GH119769", "Limit reset used, Dec 22, about 16:30"),
    ("S-GH119769", "valued at the current API list prices per model (input, 5m and 1h cache writes, cache reads, output)"),
]

def corpus_text(rel, kind):
    raw = (LANE / rel).read_bytes()
    if kind == "html":
        return strip_html(raw)
    if kind == "json-body":
        return norm(json.loads(raw.decode("utf-8")).get("body") or "")
    if kind == "json-texts":
        d = json.loads(raw.decode("utf-8"))
        return norm(" ".join((p.get("record") or {}).get("text", "") for p in d.get("posts", [])))
    raise ValueError(kind)

def main():
    (HERE / "archive").mkdir(exist_ok=True)
    (HERE / "validation").mkdir(exist_ok=True)
    # copy relied pages byte-identical + manifest
    man_lines = ["file\turl\tfetchedAt\tsha256\tbytes\thttp"]
    for sid, (url, title, rel, kind) in SOURCES.items():
        src = LANE / rel
        dst = HERE / "archive" / src.name
        shutil.copyfile(src, dst)
        sha = hashlib.sha256(dst.read_bytes()).hexdigest()
        man_lines.append(f"{src.name}\t{url} (byte-identical copy of {rel})\t{NOW}\t{sha}\t{dst.stat().st_size}\t200")
    (HERE / "MANIFEST.tsv").write_text("\n".join(man_lines) + "\n", encoding="utf-8")

    # sources.jsonl
    with (HERE / "sources.jsonl").open("w", encoding="utf-8") as f:
        for sid, (url, title, rel, kind) in SOURCES.items():
            f.write(json.dumps({"source_id": sid, "canonical_locator": url, "raw_url": url, "title": title,
                                "authors": None, "year": None, "source_type": "provider" if sid.startswith("S-") and "GH" not in sid and "BSKY" not in sid else "end_user_post",
                                "metadata_status": "url_verified", "registered_at": NOW}, ensure_ascii=False) + "\n")

    # evidence.jsonl with substring verification
    texts = {sid: corpus_text(rel, kind) for sid, (_, _, rel, kind) in SOURCES.items()}
    ev_lines, ev_ids = [], {}
    ok = bad = 0
    for i, (sid, quote) in enumerate(EVIDENCE):
        found = norm(quote) in texts[sid]
        eid = hashlib.sha256(f"{sid}|{quote}".encode()).hexdigest()[:16]
        ev_ids[(sid, quote)] = eid
        if found:
            ok += 1
        else:
            bad += 1
            print(f"QUOTE MISS {sid}: {quote[:80]}...")
        ev_lines.append(json.dumps({"evidence_id": eid, "source_id": sid, "retrieval_query": None,
                                    "locator": f"archived copy {SOURCES[sid][2]}",
                                    "quote": quote, "evidence_type": "direct_quote", "captured_at": NOW},
                                   ensure_ascii=False))
    (HERE / "evidence.jsonl").write_text("\n".join(ev_lines) + "\n", encoding="utf-8")
    print(f"quotes verified: {ok} ok, {bad} miss (total {len(EVIDENCE)})")

    # claims.jsonl (factual claims carry their quotes; synthesis claim separate)
    def ev(sid, quote):
        return ev_ids[(sid, quote)]

    claims = [
        {"text": "Fable models are included as a standard part of your plan. You can use up to 50% of your weekly usage limits on Fable models at no extra cost. [1]",
         "cited": ["S-FABLEPLAN"], "evidence": [ev("S-FABLEPLAN", EVIDENCE[0][1])]},
        {"text": "Fable models aren’t included in your plan's usage limits. You can use them with usage credits [2]",
         "cited": ["S-FABLEPLAN"], "evidence": [ev("S-FABLEPLAN", EVIDENCE[1][1])]},
        {"text": "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans. [3]",
         "cited": ["S-PROMO"], "evidence": [ev("S-PROMO", EVIDENCE[2][1])]},
        {"text": "During the offer, what you use counts half as much toward your five-hour and weekly limits. [4]",
         "cited": ["S-PROMO"], "evidence": [ev("S-PROMO", EVIDENCE[3][1])]},
        {"text": "Fable included, up to half your weekly limit [5]", "cited": ["S-PRICING"], "evidence": [ev("S-PRICING", EVIDENCE[4][1])]},
        {"text": "5x Pro usage every 5 hours and every week [6]", "cited": ["S-PRICING"], "evidence": [ev("S-PRICING", EVIDENCE[5][1])]},
        {"text": "10x Pro usage every week [7]", "cited": ["S-PRICING"], "evidence": [ev("S-PRICING", EVIDENCE[6][1])]},
        {"text": "Claude Fable 5.2 For demanding reasoning and long-horizon agentic work $8 / MTok $40 / MTok $10 / MTok $16 / MTok $0.20 / MTok [8]",
         "cited": ["S-APIPRICE"], "evidence": [ev("S-APIPRICE", EVIDENCE[7][1])]},
        {"text": "Claude Haiku 5.5 For high-volume, latency-sensitive tasks such as classification, extraction, and routing $0.10 / MTok for prompts up to 100,000 tokens $0.50 / MTok [9]",
         "cited": ["S-APIPRICE"], "evidence": [ev("S-APIPRICE", EVIDENCE[8][1])]},
        {"text": "- Five-hour limit: 100% [10]", "cited": ["S-GH114796"], "evidence": [ev("S-GH114796", EVIDENCE[9][1])]},
        {"text": "Limit reset used, Dec 22, about 16:30 [11]", "cited": ["S-GH119769"], "evidence": [ev("S-GH119769", EVIDENCE[13][1])]},
    ]
    with (HERE / "claims.jsonl").open("w", encoding="utf-8") as f:
        for c in claims:
            cid = hashlib.sha256(c["text"].encode()).hexdigest()[:16]
            f.write(json.dumps({"claim_id": cid, "section_id": "main_analysis", "text": c["text"],
                                "claim_type": "factual", "cited_source_ids": c["cited"],
                                "evidence_ids": c["evidence"], "support_status": "pending",
                                "extracted_at": NOW}, ensure_ascii=False) + "\n")

    # run_manifest.json
    (HERE / "run_manifest.json").write_text(json.dumps({
        "version": "3.0.0", "workflow_id": "WF-SILVER-DEEP-RESEARCH", "atomic_flow": "AF-DECIDE",
        "flow_step": "FS-SILVER_DEEP_RESEARCH", "question": QUESTION, "mode": "deep",
        "research_type": "default", "started_at": NOW,
        "search_cli": {"status": "not_installed", "providers_available": [],
                       "fallback_reason": "search-cli ('search') not installed in this Pi session (checked 2026-12-26/27); fallback to curl against public endpoints (HN Algolia, Bluesky api.bsky.app, Anthropic pages, GitHub API), recorded per brief"},
        "fallback_reason": "search-cli not installed; curl fallback",
        "provider_config": {"primary": "curl fallback (search-cli unavailable)", "scholarly": None},
        "assumptions": [
            {"assumption_id": "asm_00000001", "text": "Qualifying report = dated meter fraction tied to API-priced dollars/tokens for one named Fable 5.2 or Haiku 5.5 model on one named tier, measured at least partly in 2026-11-27..2026-12-27", "materiality": "high", "status": "user_confirmed"},
            {"assumption_id": "asm_00000002", "text": "Five-hour readings never convert (O80/O82); weekly to monthly x52/12; efforts pool (O87); concordant iff largest lower <= 1.20 x smallest upper (O86); a reading spanning a global reset is excluded (O112)", "materiality": "high", "status": "user_confirmed"},
            {"assumption_id": "asm_00000003", "text": "The 2026-12-21 limit record splits the partition (O83): post-Dec-21 readings sit in the new partition and measure doubled limits; the carried pre-split Fable readings stay in the old partition; Fable 5.2 on Pro is credits-only (no included allowance)", "materiality": "high", "status": "user_confirmed"},
        ]}, indent=2) + "\n", encoding="utf-8")
    print("wrote sources/evidence/claims/run_manifest + copies + MANIFEST")
    return 0

if __name__ == "__main__":
    sys.exit(main())
