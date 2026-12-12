# Redactions

`REDACTIONS.tsv` lists every committed file in this folder that contains `[REDACTED-credential-shaped]`. For each file it gives the span count, how many spans were false positives of the first, too-broad pattern, the committed file's SHA-256 and size, and whether the file has a MANIFEST row. For archived pages, the stage `MANIFEST.tsv` keeps the fetch-time hash as `sha256_at_fetch` and the committed hash as `sha256_committed`, and its `redaction` column points to the `REDACTIONS.tsv` row. Originals are not committed. Two redacted files have no MANIFEST row: `stage2/tmp_official/probe-httpsaboutfbcomnews.html`, a researcher's probe copy, and `stage2/runs/researcher-official-sonnet-high.md.jsonl`, a helper transcript that quoted a test file's example AWS key.

Hash check (2026-12-12, after redaction, against `sha256_committed`, or `sha256` where a manifest has no committed column):
- stage1: 59 pass, 0 fail
- stage2: 576 pass, 1 fail. The failing row is `devto-tag-muse.json`, which was already marked "superseded: later row for same file matches disk"; its later row passes.
- stage3: 80 pass, 0 fail (re-run 2026-12-12 ~20:55Z, after the Sonnet High repair); stage3/run1-snapshot: 28 pass, 0 fail (paths relative to stage3)
- stage4: 99 pass, 0 fail (re-run 2026-12-12 ~20:55Z)

Stages 3 and 4 were scanned with the strict pattern at about 20:55Z, every file included (archives, run transcripts and work files). Nothing matched, so nothing in Stages 3 and 4 is redacted, and their MANIFESTs keep the single fetch-time `sha256` column.
