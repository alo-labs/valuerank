#!/usr/bin/env python3
"""Stage 4 assembly: copy final report + run dir into lane, write queries.md,
append run artifacts to MANIFEST.tsv. Run: python3 -I assemble.py (inside stage4/)"""
import datetime as dt, hashlib, pathlib, shutil
HERE = pathlib.Path(__file__).resolve().parent; VAULT = HERE/"hr-vault"
RUN = VAULT/"research"/"runs"/"plan-allowance-kimi-eb57d3"; TAG="plan-allowance-kimi-eb57d3"
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
shutil.copyfile(VAULT/"research"/"notes"/f"final_report_{TAG}.md", HERE/"final_report.md")
dst = HERE/"run"
if dst.exists(): shutil.rmtree(dst)
dst.mkdir(parents=True)
for p in RUN.rglob("*"):
    if p.is_file():
        out = dst/p.relative_to(RUN); out.parent.mkdir(parents=True, exist_ok=True); shutil.copyfile(p,out)
man = HERE/"MANIFEST.tsv"; have = set(r.split("\t")[0] for r in man.read_text(encoding="utf-8").splitlines()[1:] if r.strip())
with man.open("a", encoding="utf-8") as f:
    p = HERE/"final_report.md"
    if "final_report.md" not in have: f.write(f"final_report.md\tresearch/notes/final_report_{TAG}.md (vault final report)\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n"); have.add("final_report.md")
    for p in sorted((HERE/"run").rglob("*")):
        if p.is_file():
            rel = "run/"+str(p.relative_to(HERE/"run"))
            if rel not in have: f.write(f"{rel}\tresearch/runs/{TAG}/{p.relative_to(HERE/'run')} (run artifact)\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n"); have.add(rel)
(HERE/"queries.md").write_text("# Stage 4 queries (fresh, this run; timeout 120 on every fetch)\n\nWindow for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).\n\nFresh (archived in archive/):\n- HN Algolia: \"Kimi Code weekly quota removed dollars\" (hn-s4-0.json, 0 hits); \"Kimi K3.1 Pro monthly pool\" (hn-s4-1.json, 0 hits); \"Kimi membership quota exhausted\" (hn-s4-2.json, 0 hits).\n- Bluesky searchPosts: \"Kimi Code quota limit percent\" (bsky-s4.json, 0 posts).\n- Arctic Shift r/kimi x \"Kimi Code quota\" (arctic-kimi-s4.json FAILED HTTP 500; not-reached.tsv).\n- Direct fetch: membership page re-read (kimi-membership-fresh.html, HTTP 200, byte-identical to stage-1 capture).\n\nImported byte-identical from stages 1-2 (not refetched): membership page, Wayback 2026-12-13 snapshot, help page, What's New, error reference, GitHub kimi-code #6318, HN resale comment, FAQ. Deep venue sweeps: stages 1-2 archives — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.\n", encoding="utf-8")
print("assembled final_report.md + run/ + queries.md; MANIFEST appended")
