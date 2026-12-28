#!/usr/bin/env python3
"""Stage 1 fetches: OpenCode Go docs/API (fresh), Bing, HN, Bluesky, GitHub,
Arctic Shift attempt, LINUX DO attempt, AA Tencent page. Raw bytes -> archive/,
rows -> MANIFEST.tsv, failures -> not-reached.tsv. Public pages only, no auth.
Run: python3 -I fetch_stage1.py (inside stage1/)
"""
import datetime as dt
import hashlib
import pathlib
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ARCH = HERE / "archive"
ARCH.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ValueRank research fetch; public pages only"}
MAN = HERE / "MANIFEST.tsv"
NR = HERE / "not-reached.tsv"
W0, W1 = 1795737600, 1798416000  # 2026-11-27 .. 2026-12-28 exclusive-ish (template)

def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def fetch(fname, url, sleep=0.0):
    if sleep:
        time.sleep(sleep)
    stamp = now()
    try:
        req = urllib.request.Request(url, headers=UA)
        with urllib.request.urlopen(req, timeout=120) as r:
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
    return fname

def hn(fname, query):
    q = urllib.parse.quote_plus(query)
    return fetch(fname, f"https://hn.algolia.com/api/v1/search_by_date?query={q}"
                 f"&numericFilters=created_at_i%3E{W0}%2Ccreated_at_i%3C{W1}&hitsPerPage=100")

def bsky(fname, query):
    q = urllib.parse.quote_plus(query)
    return fetch(fname, f"https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q={q}"
                 f"&since=2026-11-27T00%3A00%3A00.000Z&until=2026-12-28T00%3A00%3A00.000Z&limit=100")

def gh(fname, query):
    q = urllib.parse.quote_plus(query)
    return fetch(fname, f"https://api.github.com/search/issues?q={q}&per_page=50")

def bing(fname, query, count=20):
    q = urllib.parse.quote_plus(query)
    return fetch(fname, f"https://www.bing.com/search?q={q}&count={count}")

if __name__ == "__main__":
    MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    NR.write_text("fetchUtc\tfile\turl\tresult\n", encoding="utf-8")
    # Official OpenCode Go sources (fresh re-read; freshness lane archived 2026-12-26 copies)
    fetch("opencode-go-docs.html", "https://opencode.ai/docs/console/go/")
    fetch("opencode-go-docs.md", "https://opencode.ai/docs/console/go.md", sleep=1)
    fetch("opencode-go-v1-models.json", "https://opencode.ai/inference/go/v1/models", sleep=1)
    fetch("aa-tencent-hy4-flash.html", "https://artificialanalysis.ai/models/tencent-hy4-flash", sleep=1)
    # Bing plain web search stand-ins
    bing("bing-opencode-go-usage.html", "OpenCode Go usage limit percent dollars tokens")
    bing("bing-opencode-go-luna.html", "\"OpenCode Go\" \"GPT-6 Luna\" limit")
    bing("bing-opencode-go-ember.html", "\"OpenCode Go\" Muse Ember weekly limit")
    # HN window queries
    hn("hn-0.json", "OpenCode Go weekly limit")
    hn("hn-1.json", "OpenCode Go usage limit dollars")
    hn("hn-2.json", "opencode-go GPT-6 Luna")
    hn("hn-3.json", "OpenCode Go Muse Ember")
    hn("hn-4.json", "OpenCode Go allowance percent tokens")
    # Bluesky
    bsky("bsky-0.json", "OpenCode Go weekly limit")
    bsky("bsky-1.json", "opencode-go usage percent tokens")
    bsky("bsky-2.json", "GPT-6 Luna OpenCode Go")
    # GitHub public issue search
    gh("gh-opencode-go-limit.json", '"OpenCode Go" limit created:2026-11-27..2026-12-27')
    gh("gh-opencode-go-weekly.json", '"OpenCode Go" weekly created:2026-11-27..2026-12-27')
    gh("gh-sst-opencode-go.json", 'repo:sst/opencode "OpenCode Go" created:2026-11-27..2026-12-27')
    # sst/opencode releases (accept the JSON; never execute anything)
    fetch("gh-sst-releases.json", "https://api.github.com/repos/sst/opencode/releases?per_page=30", sleep=1)
    # Arctic Shift attempts (expected down; logged honestly)
    fetch("arctic-opencode-go.json",
          f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=opencode&after={W0}&before={W1}&query=OpenCode+Go&limit=100", sleep=3)
    fetch("arctic-claudeai-opencode.json",
          f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=ClaudeAI&after={W0}&before={W1}&query=OpenCode+Go&limit=100", sleep=3)
    fetch("linuxdo-search.html", "https://linux.do/search?q=OpenCode%20Go", sleep=1)
    print("done")
