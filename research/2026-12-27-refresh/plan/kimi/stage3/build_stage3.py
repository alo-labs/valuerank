#!/usr/bin/env python3
"""Stage 3 (Silver Bullet deep mode, by hand): sources/evidence/claims from
stage1/2 archived copies, quote substring verification, claim verification.
Run: python3 -I build_stage3.py (inside stage3/)"""
import datetime as dt, hashlib, html as htmllib, json, pathlib, re, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent; LANE = HERE.parent
SKILL_SCRIPTS = pathlib.Path("/Users/shafqat/projects/silver-bullet/sb-optimax/skills/silver-deep-research/scripts")
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
QUESTION = ("What measured end-user allowance does Kimi K3.1 Pro get on every Kimi plan "
            "(legacy Andante/Moderato/Allegretto/Allegro/Vivace and new Go/Plus/Pro/Max/Ultra) "
            "from reports measured 2026-11-27..2026-12-27, and did Kimi change any limit, price, "
            "metering, credit or availability term since 2026-12-17 (incl. the weekly-quota removal)?")
def norm(s): return re.sub(r"\s+", " ", s)
def strip_html(raw):
    s = raw.decode("utf-8", errors="replace")
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S); s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s); return norm(htmllib.unescape(s))
SOURCES = {
    "S-MEMBER": ("https://www.kimi.com/code/docs/en/kimi-code/membership.html",
                 "Kimi Code membership docs: weekly quota removed for both legacy and new plans; renamed tiers, pricing unchanged; K3.1 Pro access thresholds",
                 "stage1/archive/kimi-code-membership.html", "html"),
    "S-MEMBER-DEC13": ("https://web.archive.org/web/20261213095323id_/https://www.kimi.com/code/docs/en/kimi-code/membership.html",
                 "Wayback 2026-12-13 snapshot: legacy weekly still present (Weekly rate window Yes/No)",
                 "stage1/archive/wayback-membership-2026-12-13-dec.html", "html"),
    "S-HELP": ("https://www.kimi.com/en/help/membership/membership-update-rules",
                 "Kimi help: shared credit pool, 5-hour limit, no weekly limit, monthly refresh no rollover",
                 "stage1/archive/kimi-help-membership-update-en.html", "html"),
    "S-WHATSNEW": ("https://www.kimi.com/code/docs/en/kimi-code/whats-new.html",
                 "Kimi Code What's New: K3.1 Pro live 2026-10-23 (Plus/Moderato+); K3.2 Flash 2026-12-21; no quota announcement",
                 "stage1/archive/kimi-code-whatsnew.html", "html"),
    "S-ERR": ("https://www.kimi.com/code/docs/en/kimi-code/error-reference.html",
                 "Error reference 429 list still naming weekly (7-day) limit (stale catalogue)",
                 "stage2/archive/kimi-code-error-ref.html", "html"),
    "S-GH6318": ("https://github.com/MoonshotAI/kimi-code/issues/6318",
                 "GitHub kimi-code #6318: active International Pro rejected 403 (2026-12-13)",
                 "stage2/archive/gh-6318-pro-rejected.json", "json-body"),
    "S-HNRESALE": ("https://news.ycombinator.com/item?id=50840649",
                 "HN ShowHN comment 50840650: Wideband/Baudwell resale marketing for K3.1 Pro",
                 "stage1/archive/hn-item-kimi300.json", "json-text"),
    "S-ERR2": ("https://www.kimi.com/code/docs/en/kimi-code/faq.html",
                 "Kimi Code FAQ (no weekly-limit statement)",
                 "stage2/archive/kimi-code-faq.html", "html"),
}
EVIDENCE = [
    ("S-MEMBER", "The weekly quota limit is removed for both legacy and new plans"),
    ("S-MEMBER", "Only the rolling 5-hour rate window applies"),
    ("S-MEMBER", "Kimi membership tiers have been renamed, with pricing unchanged."),
    ("S-MEMBER", "K3.1 Pro and K3 access Moderato and above Plus and above"),
    ("S-MEMBER-DEC13", "Existing subscribers on legacy plans are not affected:"),
    ("S-MEMBER-DEC13", "Weekly rate window Yes No"),
    ("S-HELP", "Kimi Code has a rolling 5-hour usage limit and no weekly limit."),
    ("S-HELP", "Weekly usage limit Does not apply"),
    ("S-WHATSNEW", "K3.1 Pro : available on Plus / Moderato and above;"),
    ("S-ERR", "reached your weekly (7-day) usage limit"),
    ("S-GH6318", "Your current subscription does not have access to Kimi Code"),
    ("S-HNRESALE", "triple the included usage you pay for"),
]
def corpus_text(rel, kind):
    raw = (LANE/rel).read_bytes()
    if kind == "html": return strip_html(raw)
    if kind == "json-body": return norm(json.loads(raw.decode("utf-8")).get("body") or "")
    if kind == "json-text": return norm(htmllib.unescape(re.sub(r"<[^>]+>", " ", json.loads(raw.decode("utf-8")).get("text") or "")))
    raise ValueError(kind)
def main():
    (HERE/"archive").mkdir(exist_ok=True); (HERE/"validation").mkdir(exist_ok=True)
    man = ["file\turl\tfetchedAt\tsha256\tbytes\thttp"]
    for sid,(url,title,rel,kind) in SOURCES.items():
        src = LANE/rel; dst = HERE/"archive"/src.name; shutil.copyfile(src,dst)
        man.append(f"{src.name}\t{url} (byte-identical copy of {rel})\t{NOW}\t{hashlib.sha256(dst.read_bytes()).hexdigest()}\t{dst.stat().st_size}\t200")
    (HERE/"MANIFEST.tsv").write_text("\n".join(man)+"\n", encoding="utf-8")
    with (HERE/"sources.jsonl").open("w",encoding="utf-8") as f:
        for sid,(url,title,rel,kind) in SOURCES.items():
            f.write(json.dumps({"source_id":sid,"canonical_locator":url,"raw_url":url,"title":title,"authors":None,"year":None,
                                "source_type":"provider","metadata_status":"url_verified","registered_at":NOW},ensure_ascii=False)+"\n")
    texts = {sid: corpus_text(rel,kind) for sid,(_,_,rel,kind) in SOURCES.items()}
    ev_ids={}; ok=bad=0; lines=[]
    for sid,quote in EVIDENCE:
        found = norm(quote) in texts[sid]; eid = hashlib.sha256(f"{sid}|{quote}".encode()).hexdigest()[:16]; ev_ids[(sid,quote)]=eid
        if found: ok+=1
        else: bad+=1; print(f"QUOTE MISS {sid}: {quote[:80]}")
        lines.append(json.dumps({"evidence_id":eid,"source_id":sid,"retrieval_query":None,"locator":f"archived copy {SOURCES[sid][2]}",
                                 "quote":quote,"evidence_type":"direct_quote","captured_at":NOW},ensure_ascii=False))
    (HERE/"evidence.jsonl").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"quotes verified: {ok} ok, {bad} miss (total {len(EVIDENCE)})")
    def ev(s,q): return ev_ids[(s,q)]
    claims = [
        {"text":"The weekly quota limit is removed for both legacy and new plans [1]","cited":["S-MEMBER"],"evidence":[ev("S-MEMBER",EVIDENCE[0][1])]},
        {"text":"Only the rolling 5-hour rate window applies [2]","cited":["S-MEMBER"],"evidence":[ev("S-MEMBER",EVIDENCE[1][1])]},
        {"text":"Kimi membership tiers have been renamed, with pricing unchanged. [3]","cited":["S-MEMBER"],"evidence":[ev("S-MEMBER",EVIDENCE[2][1])]},
        {"text":"K3.1 Pro and K3 access Moderato and above Plus and above [4]","cited":["S-MEMBER"],"evidence":[ev("S-MEMBER",EVIDENCE[3][1])]},
        {"text":"Existing subscribers on legacy plans are not affected: [5]","cited":["S-MEMBER-DEC13"],"evidence":[ev("S-MEMBER-DEC13",EVIDENCE[4][1])]},
        {"text":"Weekly rate window Yes No [6]","cited":["S-MEMBER-DEC13"],"evidence":[ev("S-MEMBER-DEC13",EVIDENCE[5][1])]},
        {"text":"Kimi Code has a rolling 5-hour usage limit and no weekly limit. [7]","cited":["S-HELP"],"evidence":[ev("S-HELP",EVIDENCE[6][1])]},
        {"text":"Weekly usage limit Does not apply [8]","cited":["S-HELP"],"evidence":[ev("S-HELP",EVIDENCE[7][1])]},
        {"text":"K3.1 Pro : available on Plus / Moderato and above; [9]","cited":["S-WHATSNEW"],"evidence":[ev("S-WHATSNEW",EVIDENCE[8][1])]},
        {"text":"reached your weekly (7-day) usage limit [10]","cited":["S-ERR"],"evidence":[ev("S-ERR",EVIDENCE[9][1])]},
    ]
    with (HERE/"claims.jsonl").open("w",encoding="utf-8") as f:
        for c in claims:
            f.write(json.dumps({"claim_id":hashlib.sha256(c["text"].encode()).hexdigest()[:16],"section_id":"main_analysis","text":c["text"],
                                "claim_type":"factual","cited_source_ids":c["cited"],"evidence_ids":c["evidence"],"support_status":"pending","extracted_at":NOW},ensure_ascii=False)+"\n")
    (HERE/"run_manifest.json").write_text(json.dumps({
        "version":"3.0.0","workflow_id":"WF-SILVER-DEEP-RESEARCH","atomic_flow":"AF-DECIDE","flow_step":"FS-SILVER_DEEP_RESEARCH",
        "question":QUESTION,"mode":"deep","research_type":"default","started_at":NOW,
        "search_cli":{"status":"not_installed","providers_available":[],"fallback_reason":"search-cli ('search') not installed in this Pi session; fallback to curl against public endpoints (Kimi docs, HN Algolia, Bluesky, GitHub API, Wayback), recorded"},
        "fallback_reason":"search-cli not installed; curl fallback",
        "provider_config":{"primary":"curl fallback (search-cli unavailable)","scholarly":None},
        "assumptions":[
            {"assumption_id":"asm_00000001","text":"Qualifying report = dated plan meter (5-hour, weekly or monthly %) tied to API-priced dollars/tokens for ONE named K3.1 Pro on ONE named tier, measured in 2026-11-27..2026-12-27","materiality":"high","status":"user_confirmed"},
            {"assumption_id":"asm_00000002","text":"Five-hour stays five-hour; weekly->monthly x52/12; concordance O86 1.20x; efforts pool O87; archived SHA-256 copy required O165; reset-spanning excluded O112; post-change readings sit in a new partition O83/O84","materiality":"high","status":"user_confirmed"},
            {"assumption_id":"asm_00000003","text":"Weekly quota removed for both legacy and new plans (bracketed 2026-12-13..2026-12-26); earlier weekly reports do not count after it (O84)","materiality":"high","status":"user_confirmed"}]},indent=2)+"\n",encoding="utf-8")
    print("wrote sources/evidence/claims/run_manifest")
    return 0
if __name__=="__main__": sys.exit(main())
