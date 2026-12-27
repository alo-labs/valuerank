#!/usr/bin/env python3
"""Stage 1 fetcher (plain web search by direct HTTP/API, public pages only).

Saves raw bytes into ./archive/, appends rows to ./MANIFEST.tsv, failures to ./not-reached.tsv.
No cookies, tokens, logins or bypasses. Run: python3 -I fetch_stage1.py
Adapted from the anthropic-56 lane's stage-1 fetcher (same window 2026-11-27..2026-12-27).
"""
import datetime as dt
import hashlib
import pathlib
import time
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ARCH = HERE / "archive"
ARCH.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ValueRank research fetch; public pages only"}
MAN = HERE / "MANIFEST.tsv"
NR = HERE / "not-reached.tsv"

W0, W1 = 1795737600, 1798416000  # 2026-11-27 .. 2026-12-28 exclusive

def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def fetch(fname, url, sleep=0.0):
    if sleep:
        time.sleep(sleep)
    stamp = now()
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        with NR.open("a", encoding="utf-8") as f:
            f.write(f"{stamp}\t{fname}\t{url}\tHTTP {e.code} {e.reason}\n")
        print(f"FAIL {fname} HTTP {e.code}")
        return None
    except Exception as e:  # network/timeout: log, keep going
        with NR.open("a", encoding="utf-8") as f:
            f.write(f"{stamp}\t{fname}\t{url}\t{type(e).__name__}: {e}\n")
        print(f"FAIL {fname} {type(e).__name__}: {e}")
        return None
    dest = ARCH / fname
    dest.write_bytes(body)
    sha = hashlib.sha256(body).hexdigest()
    with MAN.open("a", encoding="utf-8") as f:
        f.write(f"{fname}\t{url}\t{stamp}\t{sha}\t{len(body)}\t{status}\n")
    print(f"OK {fname} {status} {len(body)} bytes")
    return dest

def hn(fname, query, after=W0, before=W1):
    q = query.replace(" ", "+")
    url = (f"https://hn.algolia.com/api/v1/search_by_date?query={q}"
           f"&numericFilters=created_at_i%3E{after}%2Ccreated_at_i%3C{before}&hitsPerPage=100")
    return fetch(fname, url)

def bsky(fname, query):
    q = query.replace(" ", "+")
    url = (f"https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q={q}"
           f"&since=2026-11-27T00%3A00%3A00.000Z&until=2026-12-28T00%3A00%3A00.000Z&limit=100")
    return fetch(fname, url)

def arctic_posts(fname, sub, query, sleep=3.0):
    q = query.replace(" ", "+")
    url = (f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit={sub}"
           f"&after={W0}&before={W1}&query={q}&limit=100")
    return fetch(fname, url, sleep=sleep)

def main():
    if not MAN.exists():
        MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    # --- Part A official pages (availability / price / metering since 2026-12-17) ---
    fetch("claude-pricing.html", "https://claude.com/pricing")
    fetch("anthropic-api-pricing.html", "https://platform.claude.com/docs/en/about-claude/pricing")
    fetch("anthropic-release-notes.html", "https://claude.com/changelog")
    fetch("anthropic-usage-limits-11145838.html",
          "https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan")
    fetch("anthropic-usage-credits.html",
          "https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans")
    fetch("anthropic-how-limits-work.html",
          "https://support.claude.com/en/articles/11647753-how-do-usage-and-length-limits-work")
    fetch("anthropic-fable-on-plan.html",
          "https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan")
    fetch("anthropic-fable-launch-offers.html",
          "https://support.claude.com/en/articles/15980113-claude-fable-5-2-launch-offers")
    fetch("anthropic-limit-reset.html",
          "https://support.claude.com/en/articles/17007452-what-is-a-limit-reset")
    fetch("anthropic-holiday-promo-19096155.html",
          "https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion")
    fetch("anthropic-models-on-your-plan.html",
          "https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code")
    fetch("anthropic-news-index.html", "https://www.anthropic.com/news")
    fetch("anthropic-status.html", "https://status.anthropic.com/")
    fetch("support-sitemap.xml", "https://support.claude.com/sitemap.xml")
    fetch("anthropic-news-index-archive.json",
          "https://www.anthropic.com/news/index.json")
    # --- Part B venues ---
    hn("hn-0.json", "Fable 5.2 weekly limit")
    hn("hn-1.json", "Haiku 5.5 weekly limit")
    hn("hn-2.json", "Claude Fable 5.2 Pro usage limit")
    hn("hn-3.json", "Claude Haiku 5.5 Max weekly")
    hn("hn-4.json", "Claude Fable plan limit dollars")
    hn("hn-5.json", "Haiku 5.5 API equivalent weekly")
    # freshness since 2026-12-17 (O167, model-specific terms)
    hn("fresh-hn-0.json", "Claude Fable 5.2 limit change December 2026", after=1797465600)
    hn("fresh-hn-1.json", "Claude Haiku 5.5 price change December 2026", after=1797465600)
    hn("fresh-hn-2.json", "Claude Fable Haiku availability plan December 2026", after=1797465600)
    arctic_posts("arctic-posts-ClaudeAI-fable52.json", "ClaudeAI", "Fable 5.2")
    arctic_posts("arctic-posts-ClaudeAI-haiku55.json", "ClaudeAI", "Haiku 5.5")
    arctic_posts("arctic-posts-ClaudeCode-fable.json", "ClaudeCode", "Fable weekly")
    arctic_posts("arctic-posts-ClaudeAI-weekly.json", "ClaudeAI", "weekly limit")
    bsky("bsky-0.json", "Fable 5.2 weekly limit")
    bsky("bsky-1.json", "Haiku 5.5 usage limit")
    bsky("bsky-2.json", "Claude Fable weekly limit dollars")
    bsky("bsky-3.json", "Claude Pro Fable 5.2 usage")
    # GitHub public issue search
    fetch("gh-search-fable52.json",
          "https://api.github.com/search/issues?q=%22Fable+5.2%22+weekly+limit+created%3A2026-11-27..2026-12-27&per_page=50",
          sleep=2.0)
    fetch("gh-search-haiku55.json",
          "https://api.github.com/search/issues?q=%22Haiku+5.5%22+created%3A2026-11-27..2026-12-27&per_page=50",
          sleep=2.0)
    # trackers (aggregators: cross-check only)
    fetch("wokey-claude-usage-limits.html", "https://wokey.ai/claude-usage-limits")
    fetch("aicodingdaily-home.html", "https://www.aicodingdaily.com/")
    # V2EX / LINUX DO public search pages (likely walled; logged either way)
    fetch("v2ex-search.html", "https://www.v2ex.com/search?q=Fable+5.2")
    fetch("linuxdo-search.html", "https://linux.do/search?q=Fable%205.2")

if __name__ == "__main__":
    main()
