"""v3.14.0 refresh raw board capture (2026-12-27): LiveBench, Bug Hunt (site copy), Vulcan, Argo.
Adapted from research/2026-12-17-ember-1-1-admission/third-party/tools/capture_all.py (same method).
Plain HTTPS only (urllib + git subprocess). No browser, no Playwright. Web content treated as data.
tbench.ai is NOT attempted here (needs a rendered browser; Orchestrator does it) -- a BLOCKED stub
entry is written to the manifest instead of any fetch.
Writes raw files + *.headers.txt + readAt.txt per board and capture.json manifests with sha256.
Run from repo root: python3 -I research/2026-12-27-refresh/third-party/tools/capture_all.py livebench bughunt vulcan argo tbench
"""
import hashlib, json, re, subprocess, sys, time
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / "research/2026-12-27-refresh/third-party"
UA = {"User-Agent": "ValueRank research capture (v3.14.0 refresh 2026-12-27)"}

def now(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def sha(b): return hashlib.sha256(b).hexdigest()

def fetch(url, dest: Path, hdr_dest: Path):
    req = Request(url, headers=UA)
    try:
        with urlopen(req, timeout=60) as r:
            body = r.read(); status = r.status; headers = dict(r.headers)
    except HTTPError as e:
        body = e.read(); status = e.code; headers = dict(e.headers or {})
    at = now()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(body)
    lines = [f"HTTP status: {status}", f"fetchedAt: {at}", f"url: {url}"]
    for k in sorted(headers): lines.append(f"{k.lower()}: {headers[k]}")
    hdr_dest.write_text("\n".join(lines)+"\n", encoding="utf-8")
    time.sleep(0.3)
    return {"url": url, "file": dest.name, "status": status, "fetchedAt": at, "bytes": len(body), "sha256": sha(body),
            "lastModified": headers.get("Last-Modified") or headers.get("last-modified"), "etag": headers.get("ETag") or headers.get("etag")}

def git_ls_remote(repo, out_file):
    at = now()
    r = subprocess.run(["git","ls-remote",repo], capture_output=True, text=True, timeout=120)
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(r.stdout, encoding="utf-8")
    (out_file.parent/"ls-remote.readAt.txt").write_text(at+"\n")
    head=None
    for line in r.stdout.splitlines():
        if line.strip().endswith("HEAD"): head=line.split()[0]
    return {"repo": repo, "fetchedAt": at, "head": head, "returncode": r.returncode, "stderr": r.stderr[:500]}

def main():
    only = set(sys.argv[1:])  # optional filter: livebench bughunt vulcan argo aicd tbench
    manifests={}
    # ---- LiveBench ----
    if not only or "livebench" in only:
        d = OUT/"livebench"; files=[]
        files.append(fetch("https://livebench.ai/", d/"index.html", d/"index.headers.txt"))
        idx=(d/"index.html").read_text(errors="replace")
        m=re.search(r"static/js/(main\.[0-9a-f]+\.js)", idx); bundle=m.group(1)
        files.append(fetch(f"https://livebench.ai/static/js/{bundle}", d/"site-main.js", d/"site-main.headers.txt"))
        site=(d/"site-main.js").read_text(errors="replace")
        rel_m=re.search(r"=\[\"(20\d{6})\"(?:,\"20\d{6}\")*\]", site)
        releases=re.findall(r'"(20\d{6})"', rel_m.group(0)) if rel_m else []
        # fallback: find the Yt list
        if not releases:
            mm=re.search(r'\[("2026\d{4}"(?:,"2026\d{4}")+)\]', site); releases=re.findall(r'"(2026\d{4})"', mm.group(1)) if mm else []
        print("LiveBench releases:", releases, "bundle:", bundle)
        for rel in releases:
            for stem,ext in [("table","csv"),("categories","json"),("cost","csv"),("notes","json"),("breakdown","json"),("llm_time","csv")]:
                files.append(fetch(f"https://livebench.ai/data/{rel}/{stem}.{ext}", d/f"{stem}-{rel}.{ext}", d/f"{stem}-{rel}.headers.txt"))
        # weights derived from categories _overall_weights (prior capture stored weights-*.json keyed by column)
        for rel in releases:
            cat=json.loads((d/f"categories-{rel}.json").read_text())
            w=cat.get("_overall_weights",{})
            bycol={col: float(w.get(name,1.0)) for name,col in [("Long Agentic","long_agentic"),("Reasoning","reasoning"),("Coding","coding"),("Browser","browser"),("Data Analysis","data_analysis"),("Research","research"),("Design","design")]}
            # write via same fetch-style hash record manually
            payload=(json.dumps(bycol,indent=1)+"\n").encode()
            (d/f"weights-{rel}.json").write_bytes(payload)
            files.append({"url": f"https://livebench.ai/data/{rel}/categories.json (_overall_weights, derived)","file": f"weights-{rel}.json","status":200,"fetchedAt":now(),"bytes":len(payload),"sha256":sha(payload),"derived":True})
        # probe next days after newest release (404 evidence) + day after 20261216..20261219
        probes=[]
        try: newest=int(releases[-1])
        except: newest=20261216
        for cand in [newest+1, newest+2, 20261217, 20261218]:
            if cand<=newest: continue
            url=f"https://livebench.ai/data/{cand}/table.csv"
            req=Request(url, headers=UA)
            try:
                with urlopen(req, timeout=30) as r: code=r.status; r.read()
            except HTTPError as e: code=e.code
            except Exception as e: code=str(e)
            probes.append(f"{url} -> {code} at {now()}")
        (d/"newer-release-probe.txt").write_text("\n".join(probes)+"\n")
        at=now(); (d/"readAt.txt").write_text(at+"\n")
        manifests["livebench"]={"source":"https://livebench.ai/","bundle":bundle,"releases":releases,"readAt":at,"files":files,"newerReleaseProbe":probes}
    # ---- Bug Hunt site copy + ls-remote ----
    if not only or "bughunt" in only:
        d=OUT/"bughunt"; files=[]
        files.append(fetch("https://bughunt.productcompass.pm/data/benchmark.json", d/"benchmark.json", d/"benchmark.headers.txt"))
        ls=git_ls_remote("https://github.com/phuryn/bug-hunt-bench", d/"ls-remote.txt")
        at=now(); (d/"readAt.txt").write_text(at+"\n")
        manifests["bughunt"]={"source":"https://bughunt.productcompass.pm/data/benchmark.json + https://github.com/phuryn/bug-hunt-bench","readAt":at,"lsRemote":ls,"files":files}
    # ---- Vulcan ----
    if not only or "vulcan" in only:
        d=OUT/"vulcan"; files=[]
        ls=git_ls_remote("https://github.com/morganlinton/VulcanBenchCOM", d/"ls-remote.txt")
        head=ls["head"] or "main"
        # raw via github raw at HEAD sha (immutable)
        for path,name in [("assets/data/swe-v4-board.csv","swe-v4-board.csv"),("leaderboard.html","leaderboard.html"),("leaderboard-v5.html","leaderboard-v5.html")]:
            files.append(fetch(f"https://raw.githubusercontent.com/morganlinton/VulcanBenchCOM/{head}/{path}", d/name, d/f"{name}.headers.txt"))
        files.append(fetch("https://vulcanbench.com/leaderboard.html", d/"leaderboard-live.html", d/"leaderboard-live.html.headers.txt"))
        at=now(); (d/"readAt.txt").write_text(at+"\n")
        manifests["vulcan"]={"source":"https://vulcanbench.com/leaderboard.html + https://github.com/morganlinton/VulcanBenchCOM","repository":"https://github.com/morganlinton/VulcanBenchCOM","headCommit":head,"readAt":at,"lsRemote":ls,"files":files}
    # ---- Argo ----
    if not only or "argo" in only:
        d=OUT/"argo"; files=[]
        files.append(fetch("https://argo-bench.com/", d/"index.html", d/"index.headers.txt"))
        idx=(d/"index.html").read_text(errors="replace")
        chunks=sorted(set(re.findall(r"_app/immutable/chunks/([A-Za-z0-9_\-]+\.js)", idx)))
        print("Argo chunks referenced:", chunks)
        for ch in chunks:
            files.append(fetch(f"https://argo-bench.com/_app/immutable/chunks/{ch}", d/ch, d/f"{ch}.headers.txt"))
        at=now(); (d/"readAt.txt").write_text(at+"\n")
        manifests["argo"]={"source":"https://argo-bench.com/","readAt":at,"files":files,"chunksReferenced":chunks}
    # ---- tbench: NOT attempted (needs a rendered browser; Orchestrator does it) ----
    if not only or "tbench" in only:
        d=OUT/"tbench"; d.mkdir(parents=True, exist_ok=True)
        manifests["tbench"]={"source":"https://www.tbench.ai/ (rendered capture BLOCKED - needs browser; not attempted per brief)","status":"BLOCKED_RENDERED_CAPTURE","readAt":None,"files":[],"note":"needs browser, Orchestrator does it. No fetch was made by this script."}
    # AICD handled by capture_aicd_stdlib.py (needs cookie session semantics)
    print(json.dumps({k: len(v.get("files",[])) for k,v in manifests.items()}, indent=1))
    (OUT/"capture-manifest.json").write_text(json.dumps(manifests,indent=1)+"\n")
    # per-board capture.json in prior shapes where applicable
    for key in manifests:
        p = OUT/key/"capture.json"
        if key=="vulcan":
            p.write_text(json.dumps(manifests[key],indent=1)+"\n")
        elif key=="argo":
            p.write_text(json.dumps(manifests[key],indent=1)+"\n")
    return 0
if __name__=="__main__": raise SystemExit(main())
