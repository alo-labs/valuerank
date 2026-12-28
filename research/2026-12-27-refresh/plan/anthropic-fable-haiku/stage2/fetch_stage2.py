#!/usr/bin/env python3
"""Stage 2 fetcher (Claude Deep Research method by hand; three lanes).

Saves raw bytes into ./archive/, rows to ./MANIFEST.tsv, failures to ./not-reached.tsv.
Public pages only, no cookies/tokens/logins. Run: python3 -I fetch_stage2.py
Adapted from the anthropic-56 lane's stage-2 fetcher (same window 2026-11-27..2026-12-27).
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
W0, W1 = 1795737600, 1798416000

def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def fetch(fname, url, sleep=0.0):
    if sleep:
        time.sleep(sleep)
    stamp = now()
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            body, status = r.read(), r.status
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
    (ARCH / fname).write_bytes(body)
    sha = hashlib.sha256(body).hexdigest()
    with MAN.open("a", encoding="utf-8") as f:
        f.write(f"{fname}\t{url}\t{stamp}\t{sha}\t{len(body)}\t{status}\n")
    print(f"OK {fname} {status} {len(body)} bytes")
    return ARCH / fname

def hn(fname, query):
    q = query.replace(" ", "+")
    return fetch(fname, f"https://hn.algolia.com/api/v1/search_by_date?query={q}"
                 f"&numericFilters=created_at_i%3E{W0}%2Ccreated_at_i%3C{W1}&hitsPerPage=100")

def bsky(fname, query):
    q = query.replace(" ", "+")
    return fetch(fname, f"https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q={q}"
                 f"&since=2026-11-27T00%3A00%3A00.000Z&until=2026-12-28T00%3A00%3A00.000Z&limit=100")

def arctic(fname, url, sleep=4.0):
    return fetch(fname, url, sleep=sleep)

def main():
    if not MAN.exists():
        MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    # OFFICIAL lane: narrow Part A re-checks (availability + holiday terms + SemiAnalysis O130)
    fetch("anthropic-fable-on-plan-s2.html",
          "https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan")
    fetch("anthropic-holiday-promo-s2.html",
          "https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion")
    fetch("semianalysis-anthropic-subscriptions.html",
          "https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x")
    # SOCIAL lane: targeted priced-measurement hunts (second observer; Haiku)
    hn("hn2-0.json", "Fable 5.2 weekly limit API dollars")
    hn("hn2-1.json", "Haiku 5.5 Pro weekly usage")
    hn("hn2-2.json", "Claude Fable Max weekly tokens cost")
    hn("hn2-3.json", "Haiku 5.5 usage limit percent dollars")
    bsky("bsky2-0.json", "Fable 5.2 weekly limit dollars tokens")
    bsky("bsky2-1.json", "Haiku 5.5 weekly usage percent")
    bsky("bsky2-2.json", "Claude Max Fable weekly allowance tokens")
    bsky("bsky2-3.json", "Fable tokens weekly limit Claude Code")
    arctic("arctic-posts-ClaudeAI-fable52-r.json",
           f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeAI&after={W0}&before={W1}&query=Fable+5.2&limit=100")
    arctic("arctic-posts-ClaudeCode-haiku55-r.json",
           f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeCode&after={W0}&before={W1}&query=Haiku+5.5%20weekly&limit=100")
    arctic("arctic-author-Apprehensive-r.json",
           f"https://arctic-shift.photon-reddit.com/api/posts/search?author=Apprehensive_Sky5123&after={W0}&before={W1}&limit=50")
    # CODE lane: claude-code repo issue searches (public API)
    fetch("gh-cc-fable52.json",
          "https://api.github.com/search/issues?q=repo%3Aanthropics%2Fclaude-code+%22Fable+5.2%22+created%3A2026-11-27..2026-12-27&per_page=50",
          sleep=2.0)
    fetch("gh-cc-haiku55-limit.json",
          "https://api.github.com/search/issues?q=repo%3Aanthropics%2Fclaude-code+%22Haiku+5.5%22+limit+created%3A2026-11-27..2026-12-27&per_page=50",
          sleep=2.0)
    fetch("gh-cc-weekly-fable.json",
          "https://api.github.com/search/issues?q=repo%3Aanthropics%2Fclaude-code+weekly+limit+Fable+created%3A2026-11-27..2026-12-27&per_page=50",
          sleep=2.0)

if __name__ == "__main__":
    main()
