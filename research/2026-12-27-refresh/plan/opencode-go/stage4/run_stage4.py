#!/usr/bin/env python3
"""Stage 4 steps 2.8-9 by hand: import stage1/2 evidence byte-identical into vault
notes; fresh-sweep notes; loci + contradiction graph. Vault in stage4/hr-vault.
Run: python3 -I run_stage4.py (inside stage4/). Adapted from anthropic-56."""
import hashlib
import json
import pathlib
import re
import shutil
import subprocess

HERE = pathlib.Path(__file__).resolve().parent
LANE = HERE.parent
VAULT = HERE / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-opencode-go-16590c"
TAG = "plan-allowance-opencode-go-16590c"
HR = str(pathlib.Path("~/.local/bin/hyperresearch").expanduser())
NOTES = VAULT / "research" / "notes"
NOTES.mkdir(parents=True, exist_ok=True)
NOW = "2026-12-27T07:55:00Z"

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:70]

def note(title, fm_extra, body):
    name = slug(title) + ".md"
    path = NOTES / name
    fm = ["---", f"title: {title}", f"tags: [{TAG}]", f"created: {NOW}"] + fm_extra + ["---", ""]
    path.write_text("\n".join(fm) + body + "\n", encoding="utf-8")
    return name

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

imports = [
    ("opencode-go-docs-plans-and-meters", "stage1/archive/opencode-go-docs.md",
     "Go docs: Go $10/month, Go Plus $40/month, Go Teams $20/member/month; 5-hour limit 20% of monthly allowance; weekly 50% resetting Monday 00:00 UTC; shared allowance across models; Muse Ember 1.1 region caveat (Meta Geographic Use Policy); per-model monthly limit shows usage if only that model is used."),
    ("opencode-go-model-api-limits", "stage1/archive/opencode-go-v1-models.json",
     "Model-list API (42 rows): GPT-6 Luna go $15/plus $60/teams $20 at $0.10/$0.50; Muse Ember 1.1 (2026-12-16) $60/$240/$65 at $0.07/$0.35, limited_regions true; hy4-flash named Hy4.1 flash (2026-11-30) $100/$200/$105 at $0.07/$0.281; Gemini 4 Argon $15 (was $30); Kimi K3.1 Pro $60; DeepSeek V4.1 Flash 1214 $100."),
    ("aa-tencent-hy4-flash-page", "stage1/archive/aa-tencent-hy4-flash.html",
     "Artificial Analysis cohort page titled Tencent Hy4 Flash (slug tencent-hy4-flash) — different name/date from the API Hy4.1 flash row; O8 dispute."),
    ("github-t3code-go-pace-fix", "stage2/archive/gh-t3code-44647.json",
     "t3code PR 44647: Go monthly pace-tick fix covering Go/Go Plus/Go Teams; verified on own subscription, screenshots only; tracker tooling, not a priced single-model reading."),
    ("hn-ember-relative-pricing-note", "stage2/archive/hn2-2.json",
     "HN comment 2026-12-17: Ember 1.1 priced at 1/5/8% of Spark 1.3 rates; author uses OpenCode Go + MuseCode; unpriced, mixed-provider anecdote."),
    ("bluesky-hy41-rename-note", "stage2/archive/bsky2-3.json",
     "Bluesky post 2026-12-26: opencode-go/hy4-flash renamed Hy4 flash -> Hy4.1 flash; corroborates O8 naming dispute."),
    ("bluesky-deepseek-weekly-anecdote", "stage1/archive/bsky-0.json",
     "Bluesky post 2026-12-03: OpenCode Go weekly limit used up on DeepSeek in 3 days; unpriced, non-cohort model."),
]
created = []
for title, rel, summary in imports:
    src = LANE / rel
    dst = HERE / "archive" / src.name
    if not dst.exists():
        shutil.copyfile(src, dst)
    n = note(title.replace("-", " ").title(),
             [f"source_file: {rel}", f"source_sha256: {sha(src)}"],
             f"# {title}\n\n{summary}\n\nArchived copy: `{rel}` (SHA-256 `{sha(src)}`, stage4/archive/{src.name}).\n")
    created.append(n)

fresh = [
    ("stage4-fresh-hn-sweeps", "stage4/archive/hn-s4-0.json",
     "Fresh HN Algolia sweep (stage 4): 'OpenCode Go weekly limit dollars tokens' 0 hits; 'GPT-6 Luna OpenCode Go usage' 0; 'Muse Ember OpenCode Go limit percent' 0. No priced observer."),
    ("stage4-fresh-bluesky-sweep", "stage4/archive/bsky-s4.json",
     "Fresh Bluesky sweep (stage 4): 'OpenCode Go limit percent dollars tokens' 0 posts. Arctic Shift retry HTTP 500 (logged, not-reached.tsv)."),
    ("opencode-go-api-fresh-reread", "stage4/archive/opencode-go-v1-models-fresh.json",
     "Fresh re-read of the Go model-list API in stage 4: all 42 rows identical to stage 1 except created epochs; docs markdown byte-identical. No limit change since stage 1."),
]
for title, rel, summary in fresh:
    src = LANE / rel
    n = note(title.replace("-", " ").title(),
             [f"source_file: {rel}", f"source_sha256: {sha(src)}"],
             f"# {title}\n\n{summary}\n")
    created.append(n)

man = HERE / "MANIFEST.tsv"
have = set(r.split("\t")[0] for r in man.read_text(encoding="utf-8").splitlines()[1:] if r.strip())
with man.open("a", encoding="utf-8") as f:
    for _, rel, _ in imports:
        src = LANE / rel
        if src.name not in have:
            f.write(f"{src.name}\t{rel} (byte-identical import from stages 1-2)\t{NOW}\t{sha(src)}\t{src.stat().st_size}\t200\n")
            have.add(src.name)
    for n in created:
        p = NOTES / n
        f.write(f"notes/{n}\tresearch/notes/{n} (vault note {TAG})\t{NOW}\t{sha(p)}\t{p.stat().st_size}\t-\n")

subprocess.run([HR, "sync"], cwd=str(VAULT), capture_output=True, text=True, timeout=120)

loci = {
    "locus_official_terms": {
        "focus": "Provider-stated terms: fees, meter shares, per-model dollar limits, Ember addition",
        "sources": ["opencode-go-docs-plans-and-meters", "opencode-go-model-api-limits"],
        "finding": "Go $10 / Plus $40 / Teams $20; 5-hour 20%, weekly 50%; GPT-6 Luna $15/$60/$20; Ember 1.1 added 2026-12-16 at $60/$240/$65 with region caveat; Argon cut (non-cohort). No cohort limit change since 2026-12-17."
    },
    "locus_enduser_measurements": {
        "focus": "End-user meter-tied measurements for one named cohort model on one named Go tier",
        "sources": ["github-t3code-go-pace-fix", "hn-ember-relative-pricing-note",
                    "bluesky-deepseek-weekly-anecdote", "stage4-fresh-hn-sweeps", "stage4-fresh-bluesky-sweep"],
        "finding": "0 eligible: tracker tooling, unpriced/mixed anecdotes, non-cohort DeepSeek; fresh sweeps 0 hits."
    },
    "locus_identity_dispute": {
        "focus": "Is API hy4-flash the AA cohort Tencent Hy4 Flash?",
        "sources": ["opencode-go-model-api-limits", "aa-tencent-hy4-flash-page", "bluesky-hy41-rename-note"],
        "finding": "No: API names it Hy4.1 flash, released 2026-11-30; AA model is Tencent Hy4 Flash. Identical token prices do not transfer identity (O8); no route."
    },
}
(RUN / "loci.json").write_text(json.dumps(loci, indent=2) + "\n", encoding="utf-8")
(RUN / "temp" / "contradiction-graph.md").write_text(
    "# Contradiction graph (stage 4, by hand)\n\n"
    "- C1 identity: API 'Hy4.1 flash' (2026-11-30) vs AA 'Tencent Hy4 Flash' — resolved by O8 (different version, no route); prices identical noted, not transferred.\n"
    "- C2 measurement: tracker tools read the meter (%) vs brief requires % tied to API $ for one model — resolved by eligibility screen (tooling ≠ measurement).\n"
    "- C3 freshness: three API reads agree except created epochs — no contradiction; limits stable since 2026-12-17.\n", encoding="utf-8")
print(f"vault notes: {len(created)}; loci written")
