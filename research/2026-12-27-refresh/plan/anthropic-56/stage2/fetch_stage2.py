#!/usr/bin/env python3
"""Stage 2 fetcher (Claude Deep Research method by hand; three lanes).

Saves raw bytes into ./archive/, rows to ./MANIFEST.tsv, failures to ./not-reached.tsv.
Public pages only, no cookies/tokens/logins. Run: python3 -I fetch_stage2.py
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
    except Exception as e:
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
    # OFFICIAL lane: narrow Part A re-checks (launch availability subsection, limits help)
    fetch("anthropic-news-opus56-launch.html", "https://www.anthropic.com/news/claude-opus-5-6")
    fetch("anthropic-models-on-your-plan.html",
          "https://support.claude.com/en/articles/14552983-models-usage-and-limits-in-claude-code")
    fetch("anthropic-limit-reset.html",
          "https://support.claude.com/en/articles/17007452-what-is-a-limit-reset")
    # SOCIAL lane: targeted priced-measurement hunts
    hn("hn2-0.json", "Opus 5.6 weekly limit API dollars")
    hn("hn2-1.json", "Sonnet 5.6 Pro weekly usage")
    hn("hn2-2.json", "Claude 5.6 Max weekly tokens cost")
    hn("hn2-3.json", "Opus 5.6 usage limit percent")
    bsky("bsky2-0.json", "Opus 5.6 weekly limit dollars tokens")
    bsky("bsky2-1.json", "Sonnet 5.6 weekly usage percent")
    bsky("bsky2-2.json", "Claude Max 5.6 weekly limit")
    bsky("bsky2-3.json", "5.6 tokens weekly limit Claude Code")
    arctic("arctic-posts-ClaudeAI-opus56-r.json",
           f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeAI&after={W0}&before={W1}&query=Opus+5.6&limit=100")
    arctic("arctic-posts-ClaudeCode-sonnet56-r.json",
           f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeCode&after={W0}&before={W1}&query=Sonnet+5.6%20weekly&limit=100")
    arctic("arctic-author-Apprehensive-r.json",
           f"https://arctic-shift.photon-reddit.com/api/posts/search?author=Apprehensive_Sky5123&after={W0}&before={W1}&limit=50")
    # CODE lane: claude-code repo issue searches (public API)
    fetch("gh-cc-opus56.json",
          "https://api.github.com/search/issues?q=repo%3Aanthropics%2Fclaude-code+%22Opus+5.6%22+created%3A2026-12-21..2026-12-27&per_page=50",
          sleep=2.0)
    fetch("gh-cc-sonnet56-limit.json",
          "https://api.github.com/search/issues?q=repo%3Aanthropics%2Fclaude-code+%22Sonnet+5.6%22+limit+created%3A2026-12-21..2026-12-27&per_page=50",
          sleep=2.0)
    fetch("gh-cc-weekly-56.json",
          "https://api.github.com/search/issues?q=repo%3Aanthropics%2Fclaude-code+weekly+limit+created%3A2026-12-21..2026-12-27&per_page=50",
          sleep=2.0)
    # X mirror of the HN front-page launch story discussion is in stage1; try fxtwitter search is unavailable -> skip, logged in README

if __name__ == "__main__":
    main()
