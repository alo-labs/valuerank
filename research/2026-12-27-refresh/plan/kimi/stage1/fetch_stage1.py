#!/usr/bin/env python3
"""Stage 1 fetcher (plain web search by direct HTTP/API, public pages only).
Saves raw bytes into ./archive/, rows to ./MANIFEST.tsv, failures to ./not-reached.tsv.
No cookies, tokens, logins or bypasses. Run: python3 -I fetch_stage1.py"""
import datetime as dt, hashlib, pathlib, time, urllib.error, urllib.request, urllib.parse
HERE = pathlib.Path(__file__).resolve().parent; ARCH = HERE/"archive"; ARCH.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ValueRank research fetch; public pages only"}
MAN = HERE/"MANIFEST.tsv"; NR = HERE/"not-reached.tsv"
W0, W1 = 1795737600, 1798416000  # 2026-11-27 .. 2026-12-28 exclusive
def now(): return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def fetch(fname, url, sleep=0.0):
    if sleep: time.sleep(sleep)
    stamp = now()
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r: body, status = r.read(), r.status
    except urllib.error.HTTPError as e:
        with NR.open("a", encoding="utf-8") as f: f.write(f"{stamp}\t{fname}\t{url}\tHTTP {e.code} {e.reason}\n")
        print(f"FAIL {fname} HTTP {e.code}"); return None
    except Exception as e:
        with NR.open("a", encoding="utf-8") as f: f.write(f"{stamp}\t{fname}\t{url}\t{type(e).__name__}: {e}\n")
        print(f"FAIL {fname} {type(e).__name__}"); return None
    (ARCH/fname).write_bytes(body); sha = hashlib.sha256(body).hexdigest()
    with MAN.open("a", encoding="utf-8") as f: f.write(f"{fname}\t{url}\t{stamp}\t{sha}\t{len(body)}\t{status}\n")
    print(f"OK {fname} {status} {len(body)} bytes"); return ARCH/fname
def hn(fname, query):
    q = urllib.parse.quote_plus(query)
    return fetch(fname, f"https://hn.algolia.com/api/v1/search_by_date?query={q}&numericFilters=created_at_i%3E{W0}%2Ccreated_at_i%3C{W1}&hitsPerPage=100")
def bsky(fname, query):
    q = urllib.parse.quote_plus(query)
    return fetch(fname, f"https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q={q}&since=2026-11-27T00%3A00%3A00.000Z&until=2026-12-28T00%3A00%3A00.000Z&limit=100")
def main():
    if not MAN.exists(): MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    # Part A official pages (fresh re-read 2026-12-27; compare with freshness 2026-12-26 hashes)
    fetch("kimi-code-membership.html", "https://www.kimi.com/code/docs/en/kimi-code/membership.html")
    fetch("kimi-code-membership-zh.html", "https://www.kimi.com/code/docs/zh/kimi-code/membership.html")
    fetch("kimi-code-whatsnew.html", "https://www.kimi.com/code/docs/en/kimi-code/whats-new.html")
    fetch("kimi-code-whatsnew-zh.html", "https://www.kimi.com/code/docs/zh/kimi-code/whats-new.html")
    fetch("kimi-code-model-config.html", "https://www.kimi.com/code/docs/en/kimi-code/model-configuration.html")
    fetch("kimi-membership-global.html", "https://www.kimi.com/en/membership")
    fetch("kimi-membership-cn.html", "https://www.kimi.com/membership")
    fetch("kimi-help-membership-update-en.html", "https://www.kimi.com/en/help/membership/membership-update-rules")
    fetch("kimi-help-membership-update-zh.html", "https://www.kimi.com/zh/help/membership/membership-update-rules")
    fetch("kimi-api-pricing-global.html", "https://platform.kimi.com/docs/pricing/chat")
    fetch("kimi-api-pricing-cn.html", "https://platform.moonshot.cn/docs/pricing/chat")
    fetch("kimi-code-home.html", "https://www.kimi.com/code")
    # Wayback CDX probes to date the weekly-quota removal (snapshot list only)
    fetch("wayback-cdx-membership.json", "https://web.archive.org/cdx/search/cdx?url=kimi.com/code/docs/en/kimi-code/membership.html&output=json&limit=50", sleep=1.0)
    fetch("wayback-cdx-announce.json", "https://web.archive.org/cdx/search/cdx?url=kimi.com/en/help/membership*&output=json&limit=50", sleep=1.0)
    # Bing plain web search (raw HTML archived; no finding rests on snippets alone)
    fetch("bing-kimi-weekly-quota.html", "https://www.bing.com/search?q="+urllib.parse.quote_plus("Kimi Code weekly quota removed 5-hour")+"&count=20", sleep=1.0)
    fetch("bing-kimi-k31pro-plan.html", "https://www.bing.com/search?q="+urllib.parse.quote_plus('"K3.1 Pro" Kimi Code plan limit dollars 5-hour')+"&count=20", sleep=1.0)
    fetch("bing-kimi-cn-weekly.html", "https://www.bing.com/search?q="+urllib.parse.quote_plus("Kimi 会员 周额度 取消 5小时")+"&count=20", sleep=1.0)
    # HN sweeps in window
    hn("hn-0.json", "Kimi Code weekly quota"); hn("hn-1.json", "Kimi K3.1 Pro limit")
    hn("hn-2.json", "Kimi membership 5-hour"); hn("hn-3.json", "Kimi Code Allegro")
    hn("hn-4.json", "Kimi Code quota dollars tokens")
    # Bluesky sweeps in window
    bsky("bsky-0.json", "Kimi Code weekly quota"); bsky("bsky-1.json", "Kimi K3.1 Pro usage limit")
    bsky("bsky-2.json", "Kimi membership 5-hour limit")
    # Reddit via Arctic Shift (r/kimi, r/LocalLLaMA)
    for i,(sub,q) in enumerate([("kimi","Kimi Code quota"),("kimi","weekly quota"),("LocalLLaMA","Kimi Code limit"),("LocalLLaMA","K3.1 Pro")]):
        url=(f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit={sub}&after={W0}&before={W1}"
             f"&query={urllib.parse.quote_plus(q)}&limit=100")
        fetch(f"arctic-{sub}-{i}.json", url, sleep=3.0)
    # GitHub issue search (public API, no token)
    for i,q in enumerate(["Kimi Code weekly quota", "K3.1 Pro limit", "kimi-cli quota"]):
        fetch(f"gh-search-{i}.json", "https://api.github.com/search/issues?q="+urllib.parse.quote_plus(q)+"&per_page=50", sleep=1.0)
    # CN/community venues: direct attempts (failures logged, never bypassed)
    fetch("v2ex-search.html", "https://www.v2ex.com/search?q="+urllib.parse.quote_plus("Kimi Code 额度"), sleep=1.0)
    fetch("linuxdo-search.html", "https://linux.do/search?q="+urllib.parse.quote_plus("Kimi Code 周额度"), sleep=1.0)
    fetch("zhihu-search.html", "https://www.zhihu.com/search?type=content&q="+urllib.parse.quote_plus("Kimi 会员 周额度"), sleep=1.0)
    fetch("bilibili-search.html", "https://search.bilibili.com/all?keyword="+urllib.parse.quote_plus("Kimi Code 额度"), sleep=1.0)
    fetch("x-search.html", "https://x.com/search?q="+urllib.parse.quote_plus("Kimi Code weekly quota")+"&src=typed_query", sleep=1.0)
    fetch("reddit-direct.html", "https://www.reddit.com/r/kimi/search/?q="+urllib.parse.quote_plus("Kimi Code quota")+"&restrict_sr=1", sleep=1.0)
    # Existing-report source topics (Oct 2026) for the re-test: public fetch attempt only
    fetch("linuxdo-3070992-kojimako.html", "https://linux.do/t/topic/3070992", sleep=1.0)
if __name__ == "__main__": main()
