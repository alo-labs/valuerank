"""Capture AI Coding Daily leaderboard via plain HTTPS (stdlib port of 2026-12-03 capture_aicd.py; requests unavailable).
Replays the page's own Livewire 'show older' update with hiddenOlderModelIds=[] . Content treated as data.
Adapted from research/2026-12-17-ember-1-1-admission/third-party/tools/capture_aicd_stdlib.py (same method).
Usage: python3 -I research/2026-12-27-refresh/third-party/tools/capture_aicd_stdlib.py <out-dir>
"""
from __future__ import annotations
import html, json, re, sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, build_opener, HTTPCookieProcessor
from http.cookiejar import CookieJar
BASE="https://aicodingdaily.com"
def now(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def main(out: Path):
    out.mkdir(parents=True, exist_ok=True)
    jar=CookieJar(); opener=build_opener(HTTPCookieProcessor(jar))
    def get(url, headers=None):
        req=Request(url, headers={"User-Agent":"ValueRank research capture (v3.14.0 refresh 2026-12-27)", **(headers or {})})
        with opener.open(req, timeout=60) as r: return r.read(), r.status, dict(r.headers)
    body,status,hdrs=get(f"{BASE}/leaderboard")
    (out/"leaderboard.html").write_bytes(body)
    (out/"leaderboard.headers.txt").write_text(f"HTTP status: {status}\nfetchedAt: {now()}\n"+"\n".join(f"{k.lower()}: {'[redacted]' if k.lower()=='set-cookie' else v}" for k,v in sorted(hdrs.items()))+"\n")
    (out/"leaderboard.readAt.txt").write_text(now()+"\n")
    text=body.decode("utf-8",errors="replace")
    csrf=re.search(r'data-csrf="([^"]+)"',text).group(1)
    update_uri=re.search(r'data-update-uri="([^"]+)"',text).group(1)
    snapshot=None
    for m in re.finditer(r'wire:snapshot="([^"]+)"',text):
        cand=html.unescape(m.group(1))
        if '"name":"public-leaderboard"' in cand: snapshot=cand; break
    if snapshot is None: raise SystemExit("no public-leaderboard snapshot")
    payload=json.dumps({"_token":csrf,"components":[{"snapshot":json.loads(snapshot),"updates":{"hiddenOlderModelIds":[]},"calls":[]}]}).encode()
    # NOTE: prior script sent snapshot as string; emulate exactly to match site expectation - retry string form if needed
    payload2=json.dumps({"_token":csrf,"components":[{"snapshot":snapshot,"updates":{"hiddenOlderModelIds":[]},"calls":[]}]}).encode()
    last_err=None
    for pl in (payload2, payload):
        req=Request(update_uri, data=pl, headers={"User-Agent":"ValueRank research capture (v3.14.0 refresh 2026-12-27)","X-Livewire":"true","Referer":f"{BASE}/leaderboard","Accept":"application/json","Content-Type":"application/json"})
        try:
            with opener.open(req, timeout=60) as r: resp=r.read(); break
        except Exception as e: last_err=e; resp=None
    if resp is None: raise SystemExit(f"livewire update failed: {last_err}")
    (out/"livewire.readAt.txt").write_text(now()+"\n")
    (out/"livewire-update-response.json").write_bytes(resp)
    effects=json.loads(resp)["components"][0]["effects"]["html"]
    (out/"leaderboard-allrows.html").write_text(effects,encoding="utf-8")
    print(f"page {len(text)} bytes; all-rows render {effects.count(chr(34)+'wire:key=')} markers; rows={effects.count('wire:key=\"row-')}")
if __name__=="__main__": main(Path(sys.argv[1]))
