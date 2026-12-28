# WBS 3a (e4b): third-party captures applied to data/

Inputs: the 2026-12-26 raw board captures (`../` = `research/2026-12-27-refresh/third-party/`), the WBS 3a
coverage and leaf searches (`../../coverage/`), the 41-row cohort (`../../aa/cohort.json`, WBS 2). No release
build, no version bump, no anchors: `data/scores.json` is untouched. Copied from the previous release's e4b
builder and adapted per PLAN.md WBS 3 item 3a (constants pointed at this capture; `BUG_COMMIT` is the full
`f74fd0b…` SHA from `../bughunt/ls-remote.txt`; `*_READ_AT` from this capture's `readAt.txt` files).

| File | What |
|---|---|
| `build_third_party.py` | The apply script: `data/bug_hunt.json` + `data/bug_hunt_scoreboard.json` (Bug Hunt pinned at `f74fd0b`; live rows only — 191 rows — so the O170 scale recomputes from the board: max planted 64.7 + max unplanted 149 = 213.7), `data/swe_tracks.json` (LiveBench 2.0 Overall release **20261106** as re-read 2026-12-26 with its identical table recorded, incl. the O227 Fable site note carried verbatim; VulcanBench v4 headline with E364 `flagNlt23` on the two judged-on-<23 rows; Argo-Bench v1.4.3; AI Coding Daily at the O236 80-point weights with the E376 sixth-column exclusion), and the legacy `data/livebench.json` extended to the 41-row cohort (matched 0, as at the previous release). Fresh Bug Hunt notes take their read date from `bug["readAt"][:10]` and their commit from `BUG_COMMIT`; carried records keep their note. Run: `PYTHONPATH=. python3 -I research/2026-12-27-refresh/third-party/e4b/build_third_party.py` (the `-I` flag drops `PYTHONPATH`, which the legacy LiveBench step needs for `valuerank.fetch_livebench`, so the run uses plain `python3` with `PYTHONPATH=.`; the builder reads only committed captures and never executes downloaded code). Second run byte-identical (proven; sha256 in `../../notes/wbs3a-notes.md`). |
| `../../coverage/apply_leaf_evidence.py` | Merges the 119 searches into `data/leaf_evidence.json` (69 added, 50 replaced, 188 → 257; second run a byte-identical no-op). `cognitionCapture`, `supplements` (3d) and the `sourceRegistry` are unchanged. |

## AI Coding Daily leaf (O236/E376)

Laravel 10 + React-TS 10 + Python 20 + Improve-Speed 20 + Edge 20 = **80 points**. The board's sixth project
column ('Bug Fixing Test' at this capture, 'Bug Finding Test' on the previous capture) and the consistency
penalty stay excluded (O236); the metric text says so in both branches, and the O215 overlap reason is not kept
(WBS 1.5 archived no project-identity evidence). A blank sixth column keeps the 80-point value with a null bug
diagnostic (the coverage builder carries it; `aicd_points` here never reads the sixth column).

## Source clocks (from this capture)

- `aiCodingDaily.updated` = 2026-12-26 (from `../aicd/capture.json` `boardUpdated` "December 26th, 2026").
- `argoBench.updated` = 2026-12-22 (the date of `../argo/rows.json`'s update instant
  2026-12-22T12:02:23+00:00; chunk `B622PqOf.js`).
- `vulcanBench.updated` = 2026-12-15 (from `../vulcan/capture.json` `boardUpdated`); the suite was archived on
  2026-12-05, worded as a dated past event.
- `livebench2Overall.updated` = 2026-11-06 (the release label 20261106); the basis records the 2026-12-26
  re-read, the byte-identical table, and this capture's HTTP Last-Modified 2026-12-22T20:53:18Z — no in-place
  edit is claimed.

## Checks

```
PYTHONPATH=. python3 research/2026-12-27-refresh/third-party/e4b/build_third_party.py   # twice: byte-identical
.venv/bin/python3 -m pytest tests/test_third_party_20261227.py -q
```

Light checks only; no full suite was run on this Mac.
