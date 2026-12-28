#!/usr/bin/env python3
"""Stage 2 (Claude Deep Research method, by hand, three lanes): targeted hunts +
open GitHub candidates by number + sst/opencode search + fresh HN/Bluesky.
Raw -> archive/, MANIFEST.tsv, not-reached.tsv. Run: python3 -I fetch_stage2.py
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

def ghsearch(fname, query):
    q = urllib.parse.quote_plus(query)
    fetch(fname, f"https://api.github.com/search/issues?q={q}&per_page=50")

if __name__ == "__main__":
    MAN.write_text("file\turl\tfetchedAt\tsha256\tbytes\thttp\n", encoding="utf-8")
    NR.write_text("fetchUtc\tfile\turl\tresult\n", encoding="utf-8")
    # Social lane: targeted priced-measurement hunts
    hn("hn2-0.json", "OpenCode Go GPT-6 Luna weekly limit dollars")
    hn("hn2-1.json", "Muse Ember OpenCode Go limit")
    hn("hn2-2.json", "Hy4 flash OpenCode Go")
    hn("hn2-3.json", "OpenCode Go monthly allowance tokens spent")
    bsky("bsky2-0.json", "OpenCode Go GPT-6 Luna limit")
    bsky("bsky2-1.json", "Muse Ember OpenCode Go weekly")
    bsky("bsky2-2.json", "OpenCode Go monthly limit percent dollars")
    bsky("bsky2-3.json", "Hy4.1 flash OpenCode Go")
    # Code lane: searches (sst/opencode via plain query, no repo: qualifier that 422'd)
    ghsearch("gh2-luna.json", '"GPT-6 Luna" "OpenCode Go" created:2026-11-27..2026-12-27')
    ghsearch("gh2-ember.json", '"Muse Ember" "OpenCode" created:2026-11-27..2026-12-27')
    ghsearch("gh2-sst.json", '"monthly_usage" OR "go limit" opencode created:2026-11-27..2026-12-27')
    # Open the strongest stage-1 candidates by number (issue/PR bodies via API)
    for slug, owner, repo, num in [
        ("t3code-44647", "pingdotgg", "t3code", 44647),
        ("openusage-5", "jabreeflor", "OpenUsage", 5),
        ("agent-orchestrator-11076", "OrchestratorInc", "agent-orchestrator", 11076),
        ("cliproxyapi-plugin-6", "esauvisky", "CLIProxyAPI-OpenCode-Go-Plugin", 6),
        ("smooth-114", "fursonek", "smooth", 114),
        ("jcode-2754", "1jehuang", "jcode", 2754),
    ]:
        fetch(f"gh-{slug}.json", f"https://api.github.com/repos/{owner}/{repo}/issues/{num}", sleep=1)
    # Arctic retries + LINUX DO retry
    fetch("arctic-opencode-s2.json",
          f"https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=opencode&after={W0}&before={W1}&query=OpenCode+Go&limit=100", sleep=3)
    fetch("linuxdo-s2.html", "https://linux.do/search?q=OpenCode%20Go%20GPT-6%20Luna", sleep=1)
    print("done")
