#!/usr/bin/env python3
"""Read-only inspection of stage-1 archives: sitemap slugs, API price rows, Fable-on-plan
text, HN/Bluesky/GitHub hit counts. Prints to stdout; writes nothing. Run: python3 -I inspect_stage1.py
"""
import html as H
import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
A = HERE / "archive"

def strip(p):
    s = (A / p).read_text(encoding="utf-8", errors="replace")
    s = re.sub(r"<script.*?</script>", " ", s, flags=re.S)
    s = re.sub(r"<style.*?</style>", " ", s, flags=re.S)
    s = re.sub(r"<[^>]+>", " ", s)
    return re.sub(r"\s+", " ", H.unescape(s))

print("=== sitemap slugs (fable/haiku/limit/reset/launch/offer) ===")
sm = (A / "support-sitemap.xml").read_text(encoding="utf-8", errors="replace")
for m in sorted(set(re.findall(r"<loc>([^<]+)</loc>", sm))):
    if re.search(r"fable|haiku|limit|reset|launch|offer|promotion", m, re.I):
        print(" ", m)

print("\n=== anthropic-fable-on-plan.html: Plan paragraphs ===")
t = strip("anthropic-fable-on-plan.html")
for kw in ["Claude Pro", "Usage credits", "Fable 5.2", "half your weekly", "included"]:
    for m in re.finditer(re.escape(kw), t):
        print(f"[{kw}] ...{t[max(0,m.start()-160):m.start()+420]}...")
        break

print("\n=== API pricing rows: Fable 5.2 / Haiku 5.5 ===")
t = strip("anthropic-api-pricing.html")
for model in ["Claude Fable 5.2", "Claude Haiku 5.5"]:
    for m in re.finditer(re.escape(model), t):
        print(f"[{model}] ...{t[m.start():m.start()+330]}...")
        break
print("[Haiku >100k context]")
i = t.find("Haiku 5.5")
print(t[i:i+700] if i >= 0 else "not found")

print("\n=== pricing page: Fable/Haiku mentions ===")
t = strip("claude-pricing.html")
for kw in ["Fable", "Haiku"]:
    idxs = [m.start() for m in re.finditer(kw, t)][:4]
    for i in idxs:
        print(f"[{kw}] ...{t[max(0,i-120):i+240]}...")

print("\n=== HN hit counts ===")
for f in ["hn-0.json", "hn-1.json", "hn-2.json", "hn-3.json", "hn-4.json", "hn-5.json",
          "fresh-hn-0.json", "fresh-hn-1.json", "fresh-hn-2.json"]:
    d = json.loads((A / f).read_text(encoding="utf-8"))
    hits = d.get("hits", [])
    print(f"{f}: nbHits={d.get('nbHits')} returned={len(hits)}")
    for h in hits[:6]:
        print(f"   - {h.get('created_at')} {h.get('title') or h.get('story_title') or ''} :: {(h.get('comment_text') or h.get('story_text') or '')[:160]}")

print("\n=== Bluesky post counts + texts ===")
for f in ["bsky-0.json", "bsky-1.json", "bsky-2.json", "bsky-3.json"]:
    d = json.loads((A / f).read_text(encoding="utf-8"))
    posts = d.get("posts", [])
    print(f"{f}: {len(posts)} posts")
    for p in posts[:8]:
        rec = p.get("record") or {}
        print(f"   - {(rec.get('createdAt') or '')[:10]} @{p.get('author',{}).get('handle','?')}: {(rec.get('text') or '')[:200]!r}")

print("\n=== GitHub Fable 5.2 search ===")
d = json.loads((A / "gh-search-fable52.json").read_text(encoding="utf-8"))
print("total_count:", d.get("total_count"))
for it in d.get("items", [])[:12]:
    print(f"   - #{it.get('number')} {(it.get('created_at') or '')[:10]} {it.get('title')}")
