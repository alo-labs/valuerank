#!/usr/bin/env python3
"""Stage 1 extra: correct Fable launch-offers URL (found in the support sitemap) +
GitHub Haiku 5.5 search retry (rate-limited in fetch_stage1.py). Public pages only.
Run: python3 -I fetch_extra.py
"""
import datetime as dt
import hashlib
import pathlib
import time
import urllib.error
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ARCH = HERE / "archive"
UA = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) ValueRank research fetch; public pages only"}
MAN = HERE / "MANIFEST.tsv"
NR = HERE / "not-reached.tsv"

def now():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def fetch(fname, url, sleep=1.0):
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
    return body

if __name__ == "__main__":
    fetch("anthropic-fable-launch-offers.html",
          "https://support.claude.com/en/articles/17506494-claude-fable-5-2-launch-offers")
    time.sleep(5)
    fetch("gh-search-haiku55.json",
          "https://api.github.com/search/issues?q=%22Haiku+5.5%22+created%3A2026-11-27..2026-12-27&per_page=50",
          sleep=2.0)
