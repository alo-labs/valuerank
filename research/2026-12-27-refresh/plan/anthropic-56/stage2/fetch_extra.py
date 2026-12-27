#!/usr/bin/env python3
"""Stage 2 extra: fetch full bodies of the GitHub candidates named in README leads."""
import datetime as dt
import hashlib
import json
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
        req = urllib.request.Request(url, headers={"User-Agent": UA["User-Agent"],
                                                     "Accept": "application/vnd.github+json"})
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

def find_numbers():
    """Locate the holiday-promotion and stale-meter issue numbers from the search JSONs."""
    out = []
    for fn in ["gh-cc-sonnet56-limit.json", "gh-cc-weekly-56.json"]:
        d = json.loads((ARCH / fn).read_text(encoding="utf-8"))
        for it in d.get("items", []):
            t = it.get("title", "")
            if "Holiday 2026 promotion" in t or "stale Ultra counts" in t or "60% of weekly" in t:
                out.append((it.get("number"), it.get("html_url"), t))
    return out

if __name__ == "__main__":
    print(find_numbers())
    for num, url, title in find_numbers():
        fetch(f"gh-cc-issue-{num}.json", f"https://api.github.com/repos/anthropics/claude-code/issues/{num}")
