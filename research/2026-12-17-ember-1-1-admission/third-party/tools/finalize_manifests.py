"""Add per-board capture.json (prior shapes) + hashes.json verification. Run after build_rows/parse steps."""
import hashlib, json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]; NEW=ROOT/"research/2026-12-17-ember-1-1-admission/third-party"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def entry(base, fname, url, status=200):
    p=base/fname; at=(base/"readAt.txt").read_text().strip() if (base/"readAt.txt").exists() else None
    return {"url":url,"file":fname,"status":status,"fetchedAt":at,"bytes":p.stat().st_size,"sha256":sha(p)}
# LiveBench capture.json
lb=NEW/"livebench"; files=[]
for fname,url in [("index.html","https://livebench.ai/"),("site-main.js","https://livebench.ai/static/js/main.66801f8e.js")]:
    files.append(entry(lb,fname,url))
for rel in ["20261014","20261025","20261106","20261216"]:
    for stem,ext in [("table","csv"),("categories","json"),("cost","csv"),("notes","json"),("breakdown","json"),("llm_time","csv"),("weights","json")]:
        files.append(entry(lb,f"{stem}-{rel}.{ext}",f"https://livebench.ai/data/{rel}/{stem}.{ext}"))
(lb/"capture.json").write_text(json.dumps({"source":"https://livebench.ai/","bundle":"main.66801f8e.js","releases":["20261014","20261025","20261106","20261216"],"readAt":(lb/"readAt.txt").read_text().strip(),"files":files},indent=1)+"\n")
# Bughunt capture.json
bh=NEW/"bughunt"
(bh/"capture.json").write_text(json.dumps({"source":"https://bughunt.productcompass.pm/data/benchmark.json + https://github.com/phuryn/bug-hunt-bench","readAt":(bh/"readAt.txt").read_text().strip(),"headCommit":"436b2f3ffeae4fbb6c38ceb06af9435549b703aa","boardUpdated":"2026-12-14","files":[entry(bh,"benchmark.json","https://bughunt.productcompass.pm/data/benchmark.json")]},indent=1)+"\n")
# Vulcan capture.json enriched
v=NEW/"vulcan"; cap=json.loads((v/"capture.json").read_text())
cap["boardUpdated"]="2026-12-15"; cap["archived"]="2026-12-05 (v4 board archived when the Frontier v5 board launched; Amazon Ergo added 2026-12-09 and Muse Ember 1.1 added 2026-12-15 on request; every column stays as published)"
(v/"capture.json").write_text(json.dumps(cap,indent=1)+"\n")
# AICD capture.json
a=NEW/"aicd"; afiles=[]
for fname,url in [("leaderboard.html","https://aicodingdaily.com/leaderboard"),("leaderboard-allrows.html","Livewire effects.html (hiddenOlderModelIds=[] replay)"),("livewire-update-response.json","Livewire update response")]:
    e=entry(a,fname,url); e["fetchedAt"]=(a/"livewire.readAt.txt").read_text().strip(); afiles.append(e)
(a/"capture.json").write_text(json.dumps({"source":"https://aicodingdaily.com/leaderboard","readAt":(a/"livewire.readAt.txt").read_text().strip(),"boardUpdated":"2026-12-15","files":afiles},indent=1)+"\n")
# tbench capture.json (BLOCKED rendered)
t=NEW/"tbench"
(t/"capture.json").write_text(json.dumps({"source":"https://www.tbench.ai/?version=4.1","status":"BLOCKED_RENDERED_CAPTURE","readAt":(t/"readAt.txt").read_text().strip(),"files":[entry(t,"index-v41.html","https://www.tbench.ai/?version=4.1"),entry(t,"index-v40.html","https://www.tbench.ai/?version=4.0")],"note":"Plain-HTTPS HTML flight payload saved as evidence only. Rendered capture (tools/capture_tbench.js logic / scripts/scrape-tb4.js logic) requires Playwright Chromium; per owner rule only the built-in browser may be used. Remote Control session must read tbench.ai in the built-in browser. Do NOT treat rows-v41.json as the rendered capture."},indent=1)+"\n")
print("manifests written")
