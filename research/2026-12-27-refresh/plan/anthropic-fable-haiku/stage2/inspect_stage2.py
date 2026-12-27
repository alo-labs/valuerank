#!/usr/bin/env python3
"""Read-only inspection of stage-2 archives: HN/Bsky counts, GitHub totals, candidate
issue bodies, SemiAnalysis figure diff anchors. Prints only. Run: python3 -I inspect_stage2.py
"""
import html as H
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "archive"

def strip(p):
    raw = (A / p).read_bytes()
    s = raw.decode("utf-8", errors="replace")
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", H.unescape(s))

print("=== HN stage-2 ===")
for f in ["hn2-0.json", "hn2-1.json", "hn2-2.json", "hn2-3.json"]:
    d = json.loads((A / f).read_text(encoding="utf-8"))
    print(f"{f}: nbHits={d.get('nbHits')}")
    for h in d.get("hits", [])[:4]:
        print(f"   - {h.get('created_at')} {(h.get('comment_text') or h.get('story_text') or h.get('title') or '')[:150]!r}")

print("\n=== Bluesky stage-2 ===")
for f in ["bsky2-0.json", "bsky2-1.json", "bsky2-2.json", "bsky2-3.json"]:
    d = json.loads((A / f).read_text(encoding="utf-8"))
    print(f"{f}: {len(d.get('posts', []))} posts")

print("\n=== GitHub totals ===")
for f in ["gh-cc-fable52.json", "gh-cc-haiku55-limit.json", "gh-cc-weekly-fable.json"]:
    d = json.loads((A / f).read_text(encoding="utf-8"))
    print(f"{f}: total_count={d.get('total_count')}")
    for it in d.get("items", [])[:6]:
        print(f"   - #{it.get('number')} {(it.get('created_at') or '')[:10]} {it.get('title')[:110]}")

print("\n=== candidate bodies (key lines) ===")
for num in [114796, 119320, 114399, 116550]:
    d = json.loads((A / f"gh-cc-issue-{num}.json").read_text(encoding="utf-8"))
    body = d.get("body") or ""
    print(f"--- #{num} {d.get('title')}")
    for line in body.splitlines():
        if re.search(r"limit|\$|token|percent|%|reset|Fable|Haiku|Ultra|Max|Pro", line) and len(line) < 300:
            print("  ", line.strip()[:280])

print("\n=== SemiAnalysis (O130 anchors) ===")
t = strip("semianalysis-anthropic-subscriptions.html")
for kw in ["$2,485", "$2,897", "Fable 5.1", "datePublished", "Oct 05, 2026"]:
    i = t.find(kw)
    print(kw, "->", t[max(0, i-80):i+200] if i >= 0 else "NOT FOUND")
print("len:", len(t))
