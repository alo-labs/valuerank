#!/usr/bin/env python3
"""Stage 2 extra: full bodies of the GitHub candidates named in the README leads, plus
the pruthvi-itribe #119769 mixed-model issue re-fetched fresh for this lane (its Fable
column is screened for the Ultra x Fable cell; byte-identical to the 5.6 lane's copy).
Run: python3 -I fetch_extra.py
"""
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
    """Locate the meter-tied candidate issues from the search JSONs."""
    want = []
    for fn in ["gh-cc-fable52.json", "gh-cc-weekly-fable.json"]:
        p = ARCH / fn
        if not p.exists():
            continue
        d = json.loads(p.read_text(encoding="utf-8"))
        for it in d.get("items", []):
            t = it.get("title", "")
            if ("exhausts Max 5-hour" in t or "Runaway Fable" in t
                    or "Fable weekly limit exhausted" in t or "Abnormally Fast" in t):
                want.append((it.get("number"), it.get("html_url"), t))
    # pruthvi-itribe's mixed-model measurement (Fable column screened here; excluded in the 5.6 lane)
    want.append((119769, "https://github.com/anthropics/claude-code/issues/119769",
                 "pruthvi-itribe mixed-model weekly measurement (Fable column)"))
    return want

if __name__ == "__main__":
    print(find_numbers())
    for num, url, title in find_numbers():
        fetch(f"gh-cc-issue-{num}.json", f"https://api.github.com/repos/anthropics/claude-code/issues/{num}")
