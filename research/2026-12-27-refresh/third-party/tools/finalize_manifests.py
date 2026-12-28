"""Add per-board capture.json (template shapes) + hashes. Run after build_rows/parse steps.
Adapted from research/2026-12-17-ember-1-1-admission/third-party/tools/finalize_manifests.py.
Heads/bundle/releases/board dates are read from capture-manifest.json/files, not hard-coded; tbench stays BLOCKED.
"""
import hashlib, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; NEW=ROOT/"research/2026-12-27-refresh/third-party"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def entry(base, fname, url, status=200):
    p=base/fname; at=(base/"readAt.txt").read_text().strip() if (base/"readAt.txt").exists() else None
    return {"url":url,"file":fname,"status":status,"fetchedAt":at,"bytes":p.stat().st_size,"sha256":sha(p)}
# LiveBench capture.json
lb=NEW/"livebench"; files=[]
_lbc=json.loads((NEW/"capture-manifest.json").read_text())["livebench"]; _bundle=_lbc.get("bundle"); _rels=_lbc.get("releases",[])
for fname,url in [("index.html","https://livebench.ai/"),("site-main.js",f"https://livebench.ai/static/js/{_bundle}")]:
    files.append(entry(lb,fname,url))
for rel in _rels:
    for stem,ext in [("table","csv"),("categories","json"),("cost","csv"),("notes","json"),("breakdown","json"),("llm_time","csv"),("weights","json")]:
        files.append(entry(lb,f"{stem}-{rel}.{ext}",f"https://livebench.ai/data/{rel}/{stem}.{ext}"))
(lb/"capture.json").write_text(json.dumps({"source":"https://livebench.ai/","bundle":_bundle,"releases":_rels,"readAt":(lb/"readAt.txt").read_text().strip(),"files":files},indent=1)+"\n")
# Bughunt capture.json
bh=NEW/"bughunt"
_bh_head=(bh/"ls-remote.txt").read_text().splitlines()[0].split()[0] if (bh/"ls-remote.txt").exists() else None
_bh_upd=json.loads((bh/"benchmark.json").read_text()).get("meta",{}).get("updated")
(bh/"capture.json").write_text(json.dumps({"source":"https://bughunt.productcompass.pm/data/benchmark.json + https://github.com/phuryn/bug-hunt-bench","readAt":(bh/"readAt.txt").read_text().strip(),"headCommit":_bh_head,"boardUpdated":_bh_upd,"files":[entry(bh,"benchmark.json","https://bughunt.productcompass.pm/data/benchmark.json")]},indent=1)+"\n")
# Vulcan capture.json enriched
v=NEW/"vulcan"; cap=json.loads((v/"capture.json").read_text())
_m=re.search(r"Updated (20\d\d-\d\d-\d\d)", (v/"leaderboard.html").read_text(errors="replace"))
cap["boardUpdated"]=_m.group(1) if _m else cap.get("boardUpdated")
_am=re.search(r"Archived (20\d\d-\d\d-\d\d)[^<]*", (v/"leaderboard.html").read_text(errors="replace"))
cap["archived"]=(_am.group(0).strip() if _am else cap.get("archived"))
(v/"capture.json").write_text(json.dumps(cap,indent=1)+"\n")
# AICD capture.json
a=NEW/"aicd"; afiles=[]
for fname,url in [("leaderboard.html","https://aicodingdaily.com/leaderboard"),("leaderboard-allrows.html","Livewire effects.html (hiddenOlderModelIds=[] replay)"),("livewire-update-response.json","Livewire update response")]:
    e=entry(a,fname,url); e["fetchedAt"]=(a/"livewire.readAt.txt").read_text().strip(); afiles.append(e)
(a/"capture.json").write_text(json.dumps({"source":"https://aicodingdaily.com/leaderboard","readAt":(a/"livewire.readAt.txt").read_text().strip(),"boardUpdated":(lambda h: (re.search(r"Last update:\s*(?:<[^>]+>\s*)*([A-Za-z]+ \d+(?:st|nd|rd|th), \d{4})", h) or [None,None])[1])( (a/"leaderboard.html").read_text(errors="replace") ),"files":afiles},indent=1)+"\n")
# tbench capture.json (BLOCKED rendered; needs browser, Orchestrator does it)
t=NEW/"tbench"; t.mkdir(parents=True, exist_ok=True)
(t/"capture.json").write_text(json.dumps({"source":"https://www.tbench.ai/","status":"BLOCKED_RENDERED_CAPTURE","readAt":None,"files":[],"note":"needs browser, Orchestrator does it. Not attempted by the v3.14.0 refresh capture (no fetch was made); the rendered capture supersedes any rows."},indent=1)+"\n")
print("manifests written")
