# VulcanBench Frontier v5 status (read 2026-12-27T02:38:00Z)

- https://vulcanbench.com/leaderboard-v5.html now answers HTTP 307 to /leaderboard.html (the archived Frontier v4 board); headers in leaderboard-v5.headers.txt (sha256 417325f4...).
- The site repository at HEAD 9dcdd8e6 (same HEAD as the 2026-12-26T23:21:47Z capture) has no v5 page or v5 board data file: full recursive tree in repo-tree-9dcdd8e.json (sha256 95f989d4..., 672 entries, not truncated). Its only board data are swe-v4-* and routine-v1.
- The home page links only leaderboard.html (v4) and no v5 page.
- On 2026-12-17 the v5 page existed (research/2026-12-17-ember-1-1-admission/third-party/vulcan/leaderboard-v5.html, 10514 bytes). It was headed "Draft data. The numbers on this page are not results. Do not cite or share them." It described twelve environments, three runs per model, at highest available effort only, and said not to pool v4 and v5 scores.
- Conclusion: there is no citable v5 board to compare against. A v4/v5 what-if cannot be computed for this release; it can only be a readiness note.
