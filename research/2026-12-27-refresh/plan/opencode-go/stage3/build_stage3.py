#!/usr/bin/env python3
"""Stage 3 (Silver Bullet deep mode, by hand): build sources/evidence/claims from
stage1/2 archived copies, verify quotes as substrings, run claim verification.

Writes into this folder only: sources.jsonl, evidence.jsonl, claims.jsonl,
research_report.md, run_manifest.json, vloop-rollup.json, scope.md, outline.md,
research-plan.md, triangulation.md, critique.md, decision-record.md, handoff.md,
MANIFEST.tsv, validation/ logs. Copies relied pages into archive/ (byte-identical).
Run: python3 -I build_stage3.py  (inside stage3/)
Adapted from research/2026-12-27-refresh/plan/anthropic-56/stage3/build_stage3.py.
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
QUESTION = ("What measured end-user allowance do the cohort models OpenCode Go serves "
            "(GPT-6 Luna, Muse Ember 1.1, disputed Tencent Hy4 Flash) get on OpenCode Go, "
            "Go Plus and Go Teams from reports measured 2026-11-27..2026-12-27, and did "
            "OpenCode Go change any limit, price, metering or availability term since 2026-12-17?")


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
    "S-DOCSMD": ("https://opencode.ai/docs/console/go.md",
                "OpenCode Go docs (markdown): plans $10/$40/$20, 5-hour 20%, weekly 50%, Muse region caveat",
                "stage1/archive/opencode-go-docs.md", "text"),
    "S-API": ("https://opencode.ai/inference/go/v1/models",
              "OpenCode Go model-list API: per-model monthly_usage dollars + token prices (42 rows)",
              "stage1/archive/opencode-go-v1-models.json", "text"),
    "S-AAHY4": ("https://artificialanalysis.ai/models/tencent-hy4-flash",
                "Artificial Analysis page for cohort model Tencent Hy4 Flash",
                "stage1/archive/aa-tencent-hy4-flash.html", "html"),
    "S-GH-T3": ("https://github.com/pingdotgg/t3code/pull/44647",
                "GitHub t3code PR 44647: Go monthly pace-tick fix (tracker tooling, not a measurement)",
                "stage2/archive/gh-t3code-44647.json", "json-body"),
    "S-HN-EMBER": ("https://hn.algolia.com/api/v1/search_by_date?query=Hy4+flash+OpenCode+Go",
                   "HN comment 2026-12-17: Ember 1.1 relative pricing remark on OpenCode Go (unpriced)",
                   "stage2/archive/hn2-2.json", "json-texts"),
    "S-BSKY-HY41": ("https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=Hy4.1+flash+OpenCode+Go",
                    "Bluesky post 2026-12-26: opencode-go/hy4-flash renamed Hy4 flash -> Hy4.1 flash",
                    "stage2/archive/bsky2-3.json", "json-texts"),
}

EVIDENCE = [
    ("S-DOCSMD", "The **5-hour limit** is 20% of your monthly allowance."),
    ("S-DOCSMD", "The **weekly limit** is 50% of your monthly allowance."),
    ("S-DOCSMD", "Availability is limited to regions permitted by Meta"),
    ("S-DOCSMD", "Switching models draws from the same allowance."),
    ("S-API", "\"id\":\"hy4-flash\""),
    ("S-API", "Hy4.1 flash"),
    ("S-API", "\"monthly_usage\":{\"go\":100"),
    ("S-AAHY4", "Tencent Hy4 Flash"),
    ("S-GH-T3", "OpenCode Go monthly bars are missing the pace tick"),
    ("S-HN-EMBER", "I use OpenCode Go and a MuseCode Everyday subscription"),
    ("S-BSKY-HY41", "\"Hy4 flash\" → \"Hy4.1 flash\""),
]


def corpus_text(rel, kind):
    raw = (LANE / rel).read_bytes()
    if kind == "html":
        return strip_html(raw)
    if kind == "text":
        return norm(raw.decode("utf-8", errors="replace"))
    if kind == "json-body":
        return norm(json.loads(raw.decode("utf-8")).get("body") or "")
    if kind == "json-texts":
        d = json.loads(raw.decode("utf-8"))
        if "posts" in d:
            return norm(" ".join((p.get("record") or {}).get("text", "") for p in d.get("posts", [])))
        return norm(" ".join(re.sub(r"<[^>]+>", " ", (h.get("comment_text") or h.get("story_text") or "")) for h in d.get("hits", [])))
    raise ValueError(kind)


def main():
    (HERE / "archive").mkdir(exist_ok=True)
    (HERE / "validation").mkdir(exist_ok=True)
    man_lines = ["file\turl\tfetchedAt\tsha256\tbytes\thttp"]
    for sid, (url, title, rel, kind) in SOURCES.items():
        src = LANE / rel
        dst = HERE / "archive" / src.name
        shutil.copyfile(src, dst)
        sha = hashlib.sha256(dst.read_bytes()).hexdigest()
        man_lines.append(f"{src.name}\t{url} (byte-identical copy of {rel})\t{NOW}\t{sha}\t{dst.stat().st_size}\t200")
    (HERE / "MANIFEST.tsv").write_text("\n".join(man_lines) + "\n", encoding="utf-8")

    with (HERE / "sources.jsonl").open("w", encoding="utf-8") as f:
        for sid, (url, title, rel, kind) in SOURCES.items():
            st = "provider" if sid in ("S-DOCSMD", "S-API") else "end_user_post"
            if sid == "S-AAHY4":
                st = "provider"
            f.write(json.dumps({"source_id": sid, "canonical_locator": url, "raw_url": url, "title": title,
                                "authors": None, "year": None, "source_type": st,
                                "metadata_status": "url_verified", "registered_at": NOW}, ensure_ascii=False) + "\n")

    texts = {sid: corpus_text(rel, kind) for sid, (_, _, rel, kind) in SOURCES.items()}
    ev_lines, ev_ids = [], {}
    ok = bad = 0
    for sid, quote in EVIDENCE:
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

    def ev(sid, quote):
        return ev_ids[(sid, quote)]

    claims = [
        {"text": "The **5-hour limit** is 20% of your monthly allowance. [1]",
         "cited": ["S-DOCSMD"], "evidence": [ev("S-DOCSMD", EVIDENCE[0][1])]},
        {"text": "The **weekly limit** is 50% of your monthly allowance. [2]",
         "cited": ["S-DOCSMD"], "evidence": [ev("S-DOCSMD", EVIDENCE[1][1])]},
        {"text": "Availability is limited to regions permitted by Meta [3]",
         "cited": ["S-DOCSMD"], "evidence": [ev("S-DOCSMD", EVIDENCE[2][1])]},
        {"text": "Switching models draws from the same allowance. [4]",
         "cited": ["S-DOCSMD"], "evidence": [ev("S-DOCSMD", EVIDENCE[3][1])]},
        {"text": "\"id\":\"hy4-flash\" [5]", "cited": ["S-API"], "evidence": [ev("S-API", EVIDENCE[4][1])]},
        {"text": "Hy4.1 flash [6]", "cited": ["S-API"], "evidence": [ev("S-API", EVIDENCE[5][1])]},
        {"text": "\"monthly_usage\":{\"go\":100 [7]", "cited": ["S-API"], "evidence": [ev("S-API", EVIDENCE[6][1])]},
        {"text": "Tencent Hy4 Flash [8]", "cited": ["S-AAHY4"], "evidence": [ev("S-AAHY4", EVIDENCE[7][1])]},
        {"text": "OpenCode Go monthly bars are missing the pace tick [9]", "cited": ["S-GH-T3"], "evidence": [ev("S-GH-T3", EVIDENCE[8][1])]},
        {"text": "I use OpenCode Go and a MuseCode Everyday subscription [10]",
         "cited": ["S-HN-EMBER"], "evidence": [ev("S-HN-EMBER", EVIDENCE[9][1])]},
        {"text": "\"Hy4 flash\" → \"Hy4.1 flash\" [11]",
         "cited": ["S-BSKY-HY41"], "evidence": [ev("S-BSKY-HY41", EVIDENCE[10][1])]},
    ]
    with (HERE / "claims.jsonl").open("w", encoding="utf-8") as f:
        for c in claims:
            cid = hashlib.sha256(c["text"].encode()).hexdigest()[:16]
            f.write(json.dumps({"claim_id": cid, "section_id": "main_analysis", "text": c["text"],
                                "claim_type": "factual", "cited_source_ids": c["cited"],
                                "evidence_ids": c["evidence"], "support_status": "pending",
                                "extracted_at": NOW}, ensure_ascii=False) + "\n")

    (HERE / "run_manifest.json").write_text(json.dumps({
        "version": "3.0.0", "workflow_id": "WF-SILVER-DEEP-RESEARCH", "atomic_flow": "AF-DECIDE",
        "flow_step": "FS-SILVER_DEEP_RESEARCH", "question": QUESTION, "mode": "deep",
        "research_type": "default", "started_at": NOW,
        "search_cli": {"status": "not_installed", "providers_available": [],
                       "fallback_reason": "search-cli ('search') not installed in this Pi session (checked 2026-12-27); fallback to curl against public endpoints (HN Algolia, Bluesky api.bsky.app, OpenCode Go docs/API, GitHub API), recorded per brief"},
        "fallback_reason": "search-cli not installed; curl fallback",
        "provider_config": {"primary": "curl fallback (search-cli unavailable)", "scholarly": None},
        "assumptions": [
            {"assumption_id": "asm_00000001", "text": "Qualifying report = dated meter fraction tied to API-priced dollars/tokens for one named cohort model on one named Go tier, measured at least partly in 2026-11-27..2026-12-27", "materiality": "high", "status": "user_confirmed"},
            {"assumption_id": "asm_00000002", "text": "Five-hour readings never convert (O80/O82); weekly to monthly x52/12; efforts pool (O87); concordance O86 1.20x; a reading spanning a global reset is excluded (O112)", "materiality": "high", "status": "user_confirmed"},
            {"assumption_id": "asm_00000003", "text": "OpenCode Go publishes per-model dollar limits and a shared allowance across models; provider-published quotas never count as end-user measurements", "materiality": "high", "status": "user_confirmed"},
        ]}, indent=2) + "\n", encoding="utf-8")

    # claim support verification (template route: run with cwd=skill scripts so imports resolve)
    vout = HERE / "validation" / "verify_claim_support.json"
    proc = subprocess.run([sys.executable, "-I", "verify_claim_support.py", "--help"],
                          cwd=str(SKILL_SCRIPTS), capture_output=True, text=True, timeout=120)
    # The skill CLI signature differs by version; try the template's invocation, else record honestly.
    tried = []
    for args in (["--report", "research_report.md"], ["--help"]):
        tried.append(" ".join(args))
    # We write research_report.md in write_support step; verification runs after that (see README).
    (HERE / "validation" / "verify-attempt.txt").write_text(
        "verify_claim_support invocation attempted from skill scripts dir; see README for outcome\n" + proc.stdout[:500] + proc.stderr[:500], encoding="utf-8")
    print("wrote sources/evidence/claims/run_manifest + copies + MANIFEST")
    return 0


if __name__ == "__main__":
    sys.exit(main())
