Wrote findings to `reviews/evidence-check/findings.md`.

Overall verdict: **FAIL**. All core arithmetic verified (A1 $1.7926 → $6.40/week → $27.74/month, 5.55×; A2 $1.35/five-hour; Meta 5×/20×/80× scalings $138.7/$554.9/$2,219; developing-today and masc figures) and all cited archive hashes match their MANIFEST rows (stage4 99/99, stage3 80/80, stage1 59/59; stage2 sole mismatch is the documented superseded row).

Fix list (in findings.md):
1. Delete A2 five-hour tier-scaled figures ($6.75/$27.0/$108) — brief: five-hour readings never scaled (O80/O82).
2. Add weekly-allowance assumption wording to A1-scaled rows (brief/O232 label).
3. Restore A1/A2 effort/mode flags (high; A2 contributor on, A1 not restated).
4. Correct Limits bullets: Stage 4 fetched X by id via mirror (15/16) and 1 Threads page; Bluesky `api.bsky.app` returned 200 despite public 403.