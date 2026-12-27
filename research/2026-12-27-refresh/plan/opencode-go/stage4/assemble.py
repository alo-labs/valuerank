#!/usr/bin/env python3
"""Stage 4 assembly: copy final report + run dir into lane, write queries.md,
append MANIFEST rows. Run: python3 -I assemble.py (inside stage4/).
Adapted from anthropic-56/stage4/assemble.py."""
import datetime as dt
import hashlib
import pathlib
import shutil

HERE = pathlib.Path(__file__).resolve().parent
VAULT = HERE / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-opencode-go-16590c"
TAG = "plan-allowance-opencode-go-16590c"
NOW = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

src = VAULT / "research" / "notes" / f"final_report_{TAG}.md"
shutil.copyfile(src, HERE / "final_report.md")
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
                f.write(f"{rel}\tresearch/runs/{TAG}/{p.relative_to(HERE / 'run')} (run artifact)\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n")

(HERE / "queries.md").write_text("""# Stage 4 queries (fresh, this run; timeout 120 on every fetch)

Window for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Fresh (archived in archive/):
- HN Algolia: "OpenCode Go weekly limit dollars tokens" (hn-s4-0.json, 0 hits); "GPT-6 Luna OpenCode Go usage" (hn-s4-1.json, 0 hits); "Muse Ember OpenCode Go limit percent" (hn-s4-2.json, 0 hits).
- Bluesky searchPosts: "OpenCode Go limit percent dollars tokens" (bsky-s4.json, 0 posts).
- Arctic Shift r/opencode x "OpenCode Go" (arctic-opencode-s4.json FAILED HTTP 500; not-reached.tsv).
- Direct fetches: Go model-list API re-read (opencode-go-v1-models-fresh.json, all 42 rows identical to stage 1 except created epochs) + docs markdown re-read (byte-identical).

Imported byte-identical from stages 1-2 (not refetched): Go docs.md, model-list API, AA Tencent Hy4 Flash page, t3code PR body, HN Ember comment search, Bluesky rename post, Bluesky DeepSeek anecdote. Deep venue sweeps: stages 1-2 archives — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
""", encoding="utf-8")
print("assembled final_report.md + run/ + queries.md; MANIFEST appended")
