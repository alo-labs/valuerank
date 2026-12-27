#!/usr/bin/env python3
"""Stage 2 (Claude's Deep Research method by hand): three lanes.
Official lane re-reads + social lane (HN items fetched, Bluesky) + code lane
(GitHub MoonshotAI issue bodies). Raw bytes -> ./archive/, rows -> MANIFEST.tsv,
failures -> not-reached.tsv. Public pages only. Run: python3 -I fetch_stage2.py"""
import datetime as dt, hashlib, pathlib, time, urllib.error, urllib.request, urllib.parse, json
HERE = pathlib.Path(__file__).resolve().parent; ARCH = HERE/"archive"; ARCH.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ValueRank research fetch; public pages only"}
MAN = HERE/"MANIFEST.tsv"; NR = HERE/"not-reached.tsv"
W0, W1 = 1795737600, 1798416000
def now(): return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def fetch(fname, url, sleep=0.0):
    if sleep: time.sleep(sleep)
    stamp = now()
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r: body, status = r.read(), r.status
    except urllib.error.HTTPError as e:
        with NR.open("a", encoding="utf-8") as f: f.write(f"{stamp}\t{fname}\t{url}\tHTTP {e.code} {e.reason}\n")
        print(f"FAIL {fname} HTTP {e.code}"); return None
    except Exception as e:
        with NR.open("a", encoding="utf-8") as f: f.write(f"{stamp}\t{fname}\t{url}\t{type(e).__name__}: {e}\n")
        print(f"FAIL {fname} {type(e).__name__}"); return None
    (ARCH/fname).write_bytes(body); sha = hashlib.sha256(body).hexdigest()
    with MAN.open("a", encoding="utf-8") as f: f.write(f"{fname}\t{url}\t{stamp}\t{sha}\t{len(body)}\t{status}\n")
    print(f"OK {fname} {status} {len(body)} bytes"); return ARCH/fname
def finishes(fname, api_url, sleep=1.0):
    return fetch(fname, api_url, sleep=sleep)
def main():
    if not MAN.exists(): MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    # official lane: fresh re-reads of FAQ/error/model pages (possible second sources for the change)
    fetch("kimi-code-faq.html", "https://www.kimi.com/code/docs/en/kimi-code/faq.html")
    fetch("kimi-code-error-ref.html", "https://www.kimi.com/code/docs/en/kimi-code/error-reference.html")
    fetch("kimi-code-model-config.html", "https://www.kimi.com/code/docs/en/kimi-code/model-configuration.html")
    # social lane: HN second-observer hunt (different phrasings) + Bluesky
    for i,q in enumerate(["Kimi Code Plus quota exhausted","Kimi Allegretto limit","Kimi Code monthly pool tokens","K3.1 Pro worth dollars"]):
        qq = urllib.parse.quote_plus(q)
        fetch(f"hn2-{i}.json", f"https://hn.algolia.com/api/v1/search_by_date?query={qq}&numericFilters=created_at_i%3E{W0}%2Ccreated_at_i%3C{W1}&hitsPerPage=100", sleep=1.0)
    for i,q in enumerate(["Kimi Code quota","K3.1 Pro limit dollars"]):
        qq = urllib.parse.quote_plus(q)
        fetch(f"bsky2-{i}.json", f"https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q={qq}&since=2026-11-27T00%3A00%3A00.000Z&until=2026-12-28T00%3A00%3A00.000Z&limit=100", sleep=1.0)
    # code lane: read the two most relevant in-window MoonshotAI bodies from stage-1 search files
    targets = [("gh-6318-pro-rejected.json","https://api.github.com/repos/MoonshotAI/kimi-code/issues/6318"),
               ("gh-6597-cn-429.json","https://api.github.com/repos/MoonshotAI/kimi-code/issues/6597")]
    s1 = HERE.parent/"stage1"/"archive"
    bodies = {}
    for fn in ["gh-moonshot-1.json"]:
        p = s1/fn
        if p.exists():
            for x in json.loads(p.read_text()).get("items",[]):
                bodies[x.get("html_url","")] = x.get("body") or ""
    for fname, api in targets:
        fetch(fname, api, sleep=1.0)
    # Reddit retry (one) + LINUX DO retry (one)
    fetch("arctic-kimi-retry.json", f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=kimi&after={W0}&before={W1}&query=Kimi+Code+quota&limit=100", sleep=3.0)
    fetch("linuxdo-retry.html", "https://linux.do/search?q=Kimi+Code", sleep=1.0)
if __name__ == "__main__": main()
