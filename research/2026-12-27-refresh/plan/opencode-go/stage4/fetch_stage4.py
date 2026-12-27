#!/usr/bin/env python3
"""Stage 4 fresh sweep: HN + Bluesky + Arctic retry + fresh API/docs re-read.
Raw -> ./archive/, MANIFEST.tsv, not-reached.tsv. Run: python3 -I fetch_stage4.py
Adapted from anthropic-56/stage4/fetch_stage4.py."""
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
W0, W1 = 1795737600, 1798416000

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

def hn(fname, query):
    q = urllib.parse.quote_plus(query)
    fetch(fname, f"https://hn.algolia.com/api/v1/search_by_date?query={q}"
                 f"&numericFilters=created_at_i%3E{W0}%2Ccreated_at_i%3C{W1}&hitsPerPage=100")

def bsky(fname, query):
    q = urllib.parse.quote_plus(query)
    fetch(fname, f"https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q={q}"
                 f"&since=2026-11-27T00%3A00%3A00.000Z&until=2026-12-28T00%3A00%3A00.000Z&limit=100")

if __name__ == "__main__":
    MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    NR.write_text("fetchUtc\tfile\turl\tresult\n", encoding="utf-8")
    hn("hn-s4-0.json", "OpenCode Go weekly limit dollars tokens")
    hn("hn-s4-1.json", "GPT-6 Luna OpenCode Go usage")
    hn("hn-s4-2.json", "Muse Ember OpenCode Go limit percent")
    bsky("bsky-s4.json", "OpenCode Go limit percent dollars tokens")
    fetch("arctic-opencode-s4.json",
          f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=opencode&after={W0}&before={W1}&query=OpenCode+Go&limit=100", sleep=3)
    fetch("opencode-go-v1-models-fresh.json", "https://opencode.ai/inference/go/v1/models", sleep=1)
    fetch("opencode-go-docs-fresh.md", "https://opencode.ai/docs/console/go.md", sleep=1)
    print("done")
