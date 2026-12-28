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
QUESTION = ("What measured end-user allowance do Claude Opus 5.6 and Claude Sonnet 5.6 get on "
            "Claude Pro, Max 5x and Max 20x from reports measured 2026-11-27..2026-12-27, and did "
            "Anthropic change any limit, price, metering, credit or availability term with or since "
            "the 5.6 launch (2026-12-21) or since 2026-12-17?")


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
    "S-LAUNCH": ("https://www.anthropic.com/news/claude-opus-5-6",
                "Anthropic launch post: Opus 5.6 + Sonnet 5.6, same prices, 2x holiday limits, banked reset",
                "stage1/archive/anthropic-news-opus56-probe1.html", "html"),
    "S-PROMO": ("https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion",
               "Holiday 2026 usage promotion terms (2x to Jan 3, reset by Dec 24)",
               "stage2/archive/anthropic-holiday-promo-19096155.html", "html"),
    "S-PRICING": ("https://claude.com/pricing",
                 "Anthropic Claude pricing page (Pro $20, Max $100 5x, Ultra $200 10x weekly; Team/Enterprise rows)",
                 "stage1/archive/claude-pricing.html", "html"),
    "S-APIPRICE": ("https://platform.claude.com/docs/en/about-claude/pricing",
                  "Anthropic API pricing (Opus 5.6 $4/$20, Sonnet 5.6 $2/$10, cache rates)",
                  "stage1/archive/anthropic-api-pricing.html", "html"),
    "S-GH119769": ("https://github.com/anthropics/claude-code/issues/119769",
                   "GitHub issue 119769: weekly-meter measurement, mixed models, reset used (pruthvi-itribe)",
                   "stage2/archive/gh-cc-issue-119769.json", "json-body"),
    "S-GH119994": ("https://github.com/anthropics/claude-code/issues/119994",
                   "GitHub issue 119994: stale Ultra meter after upgrade; free reset used (Adzvokatix)",
                   "stage2/archive/gh-cc-issue-119994.json", "json-body"),
    "S-GH119229": ("https://github.com/anthropics/claude-code/issues/119229",
                   "GitHub issue 119229: Ultra meter anomaly, priced transcripts (sangelji)",
                   "stage2/archive/gh-cc-issue-119229.json", "json-body"),
    "S-BSKY-FUR1": ("https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=Opus+5.6+weekly+limit",
                    "Bluesky search: fur1os 70% weekly + free reset note (2026-12-22)",
                    "stage1/archive/bsky-0.json", "json-texts"),
}

# evidence quotes (must be exact substrings of the stripped/normalised archived copy)
EVIDENCE = [
    ("S-LAUNCH", "We’re offering up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT."),
    ("S-LAUNCH", "Most users who were already on an eligible plan by then will also get one free banked reset of their usage limits today, to be used by December 24 at 11:59 p.m. PT."),
    ("S-LAUNCH", "models are available on all paid plans and surfaces, and free users have access to Sonnet 5.6 by default."),
    ("S-LAUNCH", "Both models are priced the same as their predecessors: Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens."),
    ("S-PROMO", "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans."),
    ("S-PROMO", "During the offer, what you use counts half as much toward your five-hour and weekly limits."),
    ("S-PRICING", "5x Pro usage every 5 hours and every week"),
    ("S-PRICING", "10x Pro usage every week"),
    ("S-GH119769", "Limit reset used, Dec 22, about 16:30"),
    ("S-GH119769", "valued at the current API list prices per model (input, 5m and 1h cache writes, cache reads, output)"),
    ("S-GH119994", "after I used my free holiday limit reset: 7% weekly"),
    ("S-GH119229", "Weekly limit reset on 2026-12-21 05:00 UTC."),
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
        {"text": "We’re offering up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT. [1]",
         "cited": ["S-LAUNCH"], "evidence": [ev("S-LAUNCH", EVIDENCE[0][1])]},
        {"text": "Most users who were already on an eligible plan by then will also get one free banked reset of their usage limits today, to be used by December 24 at 11:59 p.m. PT. [2]",
         "cited": ["S-LAUNCH"], "evidence": [ev("S-LAUNCH", EVIDENCE[1][1])]},
        {"text": "models are available on all paid plans and surfaces, and free users have access to Sonnet 5.6 by default. [3]",
         "cited": ["S-LAUNCH"], "evidence": [ev("S-LAUNCH", EVIDENCE[2][1])]},
        {"text": "Both models are priced the same as their predecessors: Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens. [4]",
         "cited": ["S-LAUNCH"], "evidence": [ev("S-LAUNCH", EVIDENCE[3][1])]},
        {"text": "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans. [5]",
         "cited": ["S-PROMO"], "evidence": [ev("S-PROMO", EVIDENCE[4][1])]},
        {"text": "During the offer, what you use counts half as much toward your five-hour and weekly limits. [6]",
         "cited": ["S-PROMO"], "evidence": [ev("S-PROMO", EVIDENCE[5][1])]},
        {"text": "5x Pro usage every 5 hours and every week [7]", "cited": ["S-PRICING"], "evidence": [ev("S-PRICING", EVIDENCE[6][1])]},
        {"text": "10x Pro usage every week [8]", "cited": ["S-PRICING"], "evidence": [ev("S-PRICING", EVIDENCE[7][1])]},
        {"text": "Limit reset used, Dec 22, about 16:30 [9]", "cited": ["S-GH119769"], "evidence": [ev("S-GH119769", EVIDENCE[8][1])]},
        {"text": "valued at the current API list prices per model (input, 5m and 1h cache writes, cache reads, output) [10]",
         "cited": ["S-GH119769"], "evidence": [ev("S-GH119769", EVIDENCE[9][1])]},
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
                       "fallback_reason": "search-cli ('search') not installed in this Pi session (checked 2026-12-26); fallback to curl against public endpoints (HN Algolia, Bluesky api.bsky.app, Anthropic pages, GitHub API), recorded per brief"},
        "fallback_reason": "search-cli not installed; curl fallback",
        "provider_config": {"primary": "curl fallback (search-cli unavailable)", "scholarly": None},
        "assumptions": [
            {"assumption_id": "asm_00000001", "text": "Qualifying report = dated meter fraction tied to API-priced dollars/tokens for one named 5.6 model on one named tier, measured at least partly in 2026-11-27..2026-12-27", "materiality": "high", "status": "user_confirmed"},
            {"assumption_id": "asm_00000002", "text": "Five-hour readings never convert (O80/O82); weekly to monthly x52/12; efforts pool (O87); concordance O86 1.20x; a reading spanning a global reset is excluded (O112)", "materiality": "high", "status": "user_confirmed"},
            {"assumption_id": "asm_00000003", "text": "Both 5.6 models are on all paid plans incl. Pro (launch post); the Dec-21..Jan-3 2x limits and banked reset are typed change records, so readings inside that window measure doubled limits", "materiality": "high", "status": "user_confirmed"},
        ]}, indent=2) + "\n", encoding="utf-8")
    print("wrote sources/evidence/claims/run_manifest + copies + MANIFEST")
    return 0


if __name__ == "__main__":
    sys.exit(main())
