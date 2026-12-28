#!/usr/bin/env python3
"""Stage 4 assembly: copy final report + run dir into the lane, write queries.md,
append vault-note rows to MANIFEST.tsv. Run: python3 -I assemble.py (inside stage4/)
"""
import datetime as dt
import hashlib
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
VAULT = HERE / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-anthropic-fable-haiku-334a6a"
TAG = "plan-allowance-anthropic-fable-haiku-334a6a"
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

# final report
src = VAULT / "research" / "notes" / f"final_report_{TAG}.md"
shutil.copyfile(src, HERE / "final_report.md")
# run dir (artifacts only, no db)
dst = HERE / "run"
if dst.exists():
    shutil.rmtree(dst)
dst.mkdir(parents=True)
for p in RUN.rglob("*"):
    if p.is_file():
        rel = p.relative_to(RUN)
        out = dst / rel
        out.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(p, out)
# shims rendered by levers
shims = RUN / "shims"
if shims.exists():
    for p in shims.rglob("*"):
        if p.is_file():
            out = dst / "shims" / p.relative_to(shims)
            out.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, out)

# good copies of the vault notes (byte-identical to hr-vault notes)
notes_dst = HERE / "notes"
notes_dst.mkdir(parents=True, exist_ok=True)
for p in (VAULT / "research" / "notes").glob("*.md"):
    shutil.copyfile(p, notes_dst / p.name)

# MANIFEST: append final_report + run artifacts not already listed
man = HERE / "MANIFEST.tsv"
have = set(r.split("\t")[0] for r in man.read_text(encoding="utf-8").splitlines()[1:] if r.strip())
with man.open("a", encoding="utf-8") as f:
    for fname, url in [("final_report.md", f"research/notes/final_report_{TAG}.md (vault final report)")]:
        p = HERE / fname
        if fname not in have:
            f.write(f"{fname}\t{url}\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n")
    for p in sorted((HERE / "run").rglob("*")):
        if p.is_file():
            rel = "run/" + str(p.relative_to(HERE / "run"))
            if rel not in have:
                key = rel.split("\t")[0]
                f.write(f"{rel}\tresearch/runs/{TAG}/{p.relative_to(HERE / 'run')} (run artifact)\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n")

(HERE / "queries.md").write_text("""# Stage 4 queries (fresh, this run; timeout 120 on every fetch)

Window for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Fresh (archived in archive/):
- HN Algolia: "Fable 5.2 weekly limit dollars" (hn-s4-0.json, 0 hits); "Haiku 5.5 Max weekly tokens" (hn-s4-1.json, 0 hits); "Claude Pro Fable 5.2 usage" (hn-s4-2.json, 1 noise hit — a story-thread comment, no measurement).
- Bluesky searchPosts: "Fable 5.2 weekly limit percent dollars" (bsky-s4.json, 0 posts).
- Arctic Shift r/ClaudeAI x "Fable 5.2" (arctic-claudeai-s4.json FAILED HTTP 301 loop; not-reached.tsv).
- Direct fetch: Fable-on-plan article re-read (anthropic-fable-on-plan-fresh.html, HTTP 200, terms unchanged).

Imported byte-identical from stages 1-2 (not refetched): pricing page, API pricing, Fable-on-plan article, Holiday 2026 promotion article, GitHub #114796/#119769/#119320/#114399 bodies, Bluesky orwamahmoud search JSON, Wokey page. Deep venue sweeps: stages 1-2 archives (HN 6+3+4 queries, Bluesky 4+4, GitHub anthropic/claude-code 129+19+63 searched in stage 2) — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
""", encoding="utf-8")
print("assembled final_report.md + run/ + queries.md; MANIFEST appended")
