# VulcanBench v4/v5 comparison — readiness note (WBS 7.2c)

v3.14.0 ships VulcanBench Frontier **v4** (owner decision O230). No v4/v5
what-if runs are made in this release. This note records why no v4/v5
comparison can be computed: there is no citable v5 board.

## Evidence

### 2026-12-17 draft v5 page ("do not cite")

On 2026-12-17 the v5 page existed at
`research/2026-12-17-ember-1-1-admission/third-party/vulcan/leaderboard-v5.html`
(10,514 bytes). It was headed as draft data — "Do not cite or share them" —
described twelve environments, three runs per model at highest available
effort only, and said not to pool v4 and v5 scores. Its data file was never
captured. The 2026-12-17 v4 page did carry an archive notice, beginning
"Archived 2026-12-05 when the Frontier v5 board launched" (8 words quoted).

### 2026-12-26 / 2026-12-27 read

From `research/2026-12-27-refresh/third-party/vulcan/capture.json` and
`third-party/vulcan/v5-status/README.md`:

- `https://vulcanbench.com/leaderboard-v5.html` answered HTTP 307 to
  `/leaderboard.html` (headers read 2026-12-27T02:38:00Z, sha256
  `417325f4e125894495294caaf4038b0da5a74875209797a4e7ca3b74374d835f`).
- The site repository `morganlinton/VulcanBenchCOM` at HEAD
  `9dcdd8e6df93831b3763e5f7616e752671322d34` had no v5 page or v5 board data
  file: recursive tree `repo-tree-9dcdd8e.json` (672 entries, not truncated,
  sha256 `95f989d42ad8311162384c9c2b07557f229d1258469279e4c43fd7cbba9b611f`),
  whose only board datasets were `swe-v4-*` and `routine-v1` (the tree
  also contains `assets/data/analysis-*`, `assets/data/report-*` and
  `assets/data/verdict-*` directories; none is a v5 board).
- The live and repo v4 pages were byte-identical
  (sha256 `b23996ae439b3ca0009c697bd2837c784eb42ce82da55fddc0ba427701b8460e`,
  86,139 bytes; page "Updated 2026-12-15", 23 tasks, 23 models, 106
  model×effort columns, 2399 runs) and showed no archive notice.
- `assets/data/swe-v4-board.csv` at HEAD was sha256
  `94d9c9b0929b8c30d48722a921badd9e2d90856d608abec5992c4349f3695611`
  (20,226 bytes; byte-identical to the 2026-12-17 capture's CSV).

### Rehearsal-day re-read, 2026-12-27T10:39:17Z

Fetched with `curl` from the shell (no browser; fetched content treated as
data, never executed) into
`research/2026-12-27-refresh/third-party/vulcan/v5-status/reread-20261227T1039Z/`
(`readAt.txt` = `2026-12-27T10:39:17Z`). Per-item comparison with the
2026-12-26/27 facts above:

| Item | Verdict | Evidence |
|---|---|---|
| v5 page headers (`curl -sSI`, no redirect follow) | **SAME** | HTTP/2 307, `location: /leaderboard.html` (`leaderboard-v5.headers.txt`, sha256 `76485cd5c0ff2b3c786503ba905a1a9f6439bf9bb79e6c41e9d2a6cbebce2517`). Only the `date`/`x-vercel-id` headers differ, as expected for a new fetch. |
| Repository HEAD | **SAME** | `head.json` (GitHub API `commits/HEAD`, sha256 `54b3a4a59f9c458b72fa87d8be840ad8d3c588a6b25a148b26ab07044980e3cd`): `sha` = `9dcdd8e6df93831b3763e5f7616e752671322d34`, same as 2026-12-26. Repo metadata also saved as `repo.json`. |
| Recursive tree; any v5 page/data | **SAME** | `repo-tree-9dcdd8e6df93831b3763e5f7616e752671322d34.json` (sha256 `7fde2a9d61f03814b741a1b1d9a6ce0f2c2f7f74c2f4cbc307cc0947d4935968`): 672 entries, `truncated: false`, path/blob-sha set identical to `repo-tree-9dcdd8e.json`; zero paths containing `v5`. Present: `leaderboard.html`, `leaderboard.json`, `leaderboard-v4.js`, `assets/data/swe-v4-board.csv` and other `swe-v4-*`/`routine-v1` board data. The tree also contains `assets/data/analysis-*`, `assets/data/report-*` and `assets/data/verdict-*` directories, but none is a v5 board. No v5 page or v5 board data file exists. |
| Live v4 page body | **SAME** | `leaderboard-live.html` sha256 `b23996ae439b3ca0009c697bd2837c784eb42ce82da55fddc0ba427701b8460e`, byte-identical to the 2026-12-26 capture. |
| Repo copy of `leaderboard.html` at HEAD | **SAME** | `leaderboard-repo.html` sha256 `b23996ae439b3ca0009c697bd2837c784eb42ce82da55fddc0ba427701b8460e`; byte-identical to the live page. |
| `assets/data/swe-v4-board.csv` at HEAD | **SAME** | `swe-v4-board.csv` sha256 `94d9c9b0929b8c30d48722a921badd9e2d90856d608abec5992c4349f3695611` — identical to the copy the release uses at `research/2026-12-27-refresh/third-party/vulcan/swe-v4-board.csv` (same sha256, `cmp` clean; the `vulcanBench` locators in `data/swe_tracks.json` cite this same hash prefix `94d9c9b0929b`). |
| Archive notice on the v4 page | **SAME as 2026-12-26 (absent in both)** | Absent in both `leaderboard-live.html` and `leaderboard-repo.html`: zero hits for `archiv`, `superseded`, `lb-archived` or "only on request"; the title is "Frontier v4 leaderboard | VulcanBench" with no "(archived)". (It was present on the 2026-12-17 page — see the banner-removal statement below.) |

`SHA256SUMS` in the reread directory hashes every saved file in it
(`head.json`, `repo.json`, both HTML pages, the v5 headers, the tree JSON,
`readAt.txt`, the CSV) and verifies with `shasum -a 256 -c SHA256SUMS`.

Overall: **every item SAME** as the 2026-12-26/27 facts. Nothing differs,
so no amendment of r249, `emit_docs.py` or `third-party/README.md` is
triggered by this re-read, and the AGENTS.md clause in 7.2c has been added.

## Conclusion

The v4/v5 comparison **cannot be computed**: no citable v5 board exists.
The live v5 URL redirects to v4, the repository at HEAD contains no v5 page
or board data, and the two captured v5 pages (2026-12-08,
`research/2026-12-08-adopt-vulcan-argo/vulcan/leaderboard-v5.html`;
2026-12-17,
`research/2026-12-17-ember-1-1-admission/third-party/vulcan/leaderboard-v5.html`)
were headed draft/"do not cite" and no board-data file for either was
captured. v3.14.0 therefore
ships v4 unchanged (O230); this note informs a later release. If a citable
v5 board with data appears before 7.2a, it is to be archived with SHA-256
and its updated date and recorded here as input for a later release.

## Rows that would need a v5 row to rank

Until the owner moves the leaf to v5 by a later decision (O230), a
configuration with no v4 row cannot be ranked in any ranking.

PLAN.md's WBS 7.2c parenthetical named a 10-row subset (all nine Claude
5.6 rows and GPT-6.3 Astra low); this note supersedes that subset with the
full list below, derived from the build data. The cohort file
`research/2026-12-27-refresh/aa/cohort.json`, key `configurations`, lists
41 configuration ids; `data/swe_tracks.json`, key `records` filtered to
`leaf` = `vulcanBench`, lists 25 `modelId`s, all in that cohort; 41 − 25 =
16 cohort configurations have no VulcanBench v4 record.
`research/2026-12-27-refresh/coverage/coverage-2026-12-27.json`, key
`counts["vulcan-bench"]`, corroborates this (`exact`: 25, `absent`: 16).
The 16 configurations are listed in the two groups below (14 + 2 = 16).

All 16 were verified against the data the build reads: none has a
`vulcanBench` record in `data/swe_tracks.json`. Their other records there
break down as: 3 with no record at all, 9 with exactly `aiCodingDaily` +
`argoBench` records, 2 with only an `argoBench` record, 1 with only a
`livebench2Overall` record, and 1 with only an `aiCodingDaily` record
(3 + 9 + 2 + 1 + 1 = 16). None appears in the VulcanBench v4 board CSV at
`research/2026-12-27-refresh/third-party/vulcan/swe-v4-board.csv` (106 data
rows; `model` column counts: Opus 5.5 ×5 and Sonnet 5.5 ×5 only for those
families, GPT-6 Astra ×5 and GPT-6.2 Astra ×5 — no GPT-6.3 Astra row —
and no Tencent Hy4 Flash row).

Per-ranking analysis is from
`research/2026-12-27-refresh/coverage/coverage-2026-12-27.json`, key
`membership.perConfiguration` (one entry per `modelId`), field
`missingByRanking`, with ranking keys `common` (label "ValueRank
ranking"), `max` (label "Frontier Leaders ranking") and `aicd` (label "AI
Coding Daily ranking") per `membership.tracks` in the same file;
`vulcanBench` is a leaf of all three tracks there. In the tables, "misses
besides `vulcanBench`" means `missingByRanking[ranking]` with
`vulcanBench` removed, and "Yes" means `missingByRanking[ranking]` is
exactly `["vulcanBench"]`, so a v5 (or v4) VulcanBench row alone would
leave no missing leaf in that ranking on that file's data; "No" means it
would still miss the leaves named.

### A VulcanBench row alone would rank it in at least one ranking (14)

All 14 miss only `vulcanBench` in `common`, so a VulcanBench row alone
would leave `common` complete for each. In the other rankings: 9 would
also rank in `aicd` but not in `max`, 4 in neither `max` nor `aicd`, and 1
(the GPT-6.3 Astra max row below) in both `common` and `max` (Frontier
Leaders) but not in `aicd` (9 + 4 + 1 = 14).

| Configuration (`modelId`) | `common`: misses besides `vulcanBench`; row alone ranks? | `max` (Frontier Leaders): misses besides `vulcanBench`; row alone ranks? | `aicd` (AI Coding Daily): misses besides `vulcanBench`; row alone ranks? |
|---|---|---|---|
| `gpt-6.3-astra-low` | —; Yes | `livebench2Overall`; No | —; Yes |
| `gpt-6.3-astra-medium` | —; Yes | `livebench2Overall`; No | —; Yes |
| `gpt-6.3-astra-high` | —; Yes | `livebench2Overall`; No | —; Yes |
| `gpt-6.3-astra-xhigh` | —; Yes | `livebench2Overall`; No | `aiCodingDaily`; No |
| `gpt-6.3-astra` | —; Yes | —; Yes | `aiCodingDaily`, `argoBench`; No |
| `claude-opus-5-6` | —; Yes | `livebench2Overall`; No | `aiCodingDaily`, `argoBench`; No |
| `claude-opus-5-6-xhigh` | —; Yes | `livebench2Overall`; No | `aiCodingDaily`; No |
| `claude-opus-5-6-high` | —; Yes | `livebench2Overall`; No | —; Yes |
| `claude-opus-5-6-medium` | —; Yes | `livebench2Overall`; No | —; Yes |
| `claude-opus-5-6-low` | —; Yes | `livebench2Overall`; No | —; Yes |
| `claude-sonnet-5-6` | —; Yes | `livebench2Overall`; No | `aiCodingDaily`, `argoBench`; No |
| `claude-sonnet-5-6-high` | —; Yes | `livebench2Overall`; No | —; Yes |
| `claude-sonnet-5-6-medium` | —; Yes | `livebench2Overall`; No | —; Yes |
| `claude-sonnet-5-6-low` | —; Yes | `livebench2Overall`; No | —; Yes |

### A VulcanBench row alone would still miss another leaf in every ranking (2)

Both rows below miss `bugHunt` besides `vulcanBench` in `common` (and in
`max` and `aicd`), so a VulcanBench row alone would rank neither in any
ranking; each would still miss the leaves named in the table.

| Configuration (`modelId`) | `common`: misses besides `vulcanBench`; row alone ranks? | `max` (Frontier Leaders): misses besides `vulcanBench`; row alone ranks? | `aicd` (AI Coding Daily): misses besides `vulcanBench`; row alone ranks? |
|---|---|---|---|
| `gpt-6.3-astra-persistent` | `bugHunt`; No | `bugHunt`, `livebench2Overall`; No | `bugHunt`, `aiCodingDaily`, `argoBench`; No |
| `tencent-hy4-flash` | `bugHunt`; No | `bugHunt`, `livebench2Overall`; No | `bugHunt`, `argoBench`; No |

## V4 banner removal — what the release does about it

PLAN 7.2c requires this note to state the v4 banner removal: the v4 page
lost its archive notice between 2026-12-17 and 2026-12-26 (the CSV stayed
byte-identical), so "v4 runs only on request" is now unconfirmed. Today's
re-read confirms the position is unchanged since 2026-12-26: neither the
live page nor the repo copy at HEAD shows any archive notice.

What the release does about the banner: it does not rely on the page's
banner for the leaf's status. The board is described in dated terms —
archived 2026-12-05 as a dated past event; at the 2026-12-26 capture (and
again at this 2026-12-27 re-read) the v4 page showed no archive notice —
and "v4 runs only on request" is not asserted as a present-tense fact in
the release documents. The removal changes no data: v3.14.0 ships the v4
board exactly as published, CSV byte-identical, and the absence of the
banner does not move the leaf to v5 or rank any configuration that has no
v4 row.

## swe_tracks check

`data/swe_tracks.json` still names v4: field `sources.vulcanBench.benchmark`
= "VulcanBench Frontier v4 (archived suite; combined score)" (with
`sources.vulcanBench.url` = `https://vulcanbench.com/leaderboard.html` and
`updated` = `2026-12-15`).

## 7.2a ranked/listed figures

7.2a rehearsal, pinned 2026-12-28T00:30:00Z; the real cutoff build replaces these if they differ. Source commit 2533d740. Full record: `release/rehearsal-7.2a/record.md`.

| Ranking | Ranked | Listed | Cohort | `labelGate` | `releaseHold.hold` |
|---|---|---|---|---|---|
| ValueRank (common) | 20 | 21 | 41 | none withheld (null) | **true** (API clip gate; Claude Fable 5.2 clipped beyond factor limit) |
| Frontier Leaders (max) | 5 | 36 | 41 | withheld (O187: like-for-like check cannot be computed below the 8-row floor) | **true** (API clip gate; Claude Fable 5.2 clipped beyond factor limit) |
| AI Coding Daily (aicd) | 10 | 31 | 41 | none withheld (null) | false |

Top-level `releaseHold` is `{"hold": true, "heldRankings": ["common", "max"]}`. The rehearsal's `regen.sh` stopped at `build:docs` (`KeyError: 'claude-opus-5-5'` in the site worked example, which left the cohort); figures above are from the rebuilt `data/scores.json` before that failure. No v5 row exists for any of the 16 configurations above, so none ranks via VulcanBench in this release.
