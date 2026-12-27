**Verdict: PASS.** Report written to `/Users/shafqat/projects/valuerank-lanes/run/v-f-x4-opencode.report.md` (only file written; all probes on `/private/tmp` copies).

Highlights:
- All 8 v-x4 objections (1 High, 4 Medium, 3 Low) applied at the prescribed sites, with file:line evidence.
- Checker exits 0 (41 PASS); non-vacuous — 3/3 mutations on tmp copies fail (Luna list, Argon `modelIds`, README arithmetic), and new-checker-vs-HEAD deliverables reproduces exactly the claimed red (12 failures, exit 1).
- Argon/Kimi/Ember load through `profile_records/splitting/applies` hitting exactly 1/1/0 scoped routes vs 14/14/14 unscoped, as claimed. DeepSeek/Hy4.1 exclusion is by label-instructed omission from `partitionSplits` (plan_admission never reads `adoption`) — flagged for 4.3.
- No verdict/admitted-cell/route/archive/MANIFEST change vs HEAD (94/94 SHAs recomputed); lane diff confined to 9 files in `plan/opencode-go/`.
- Two Low residuals noted (stale Luna list in `stage1/README.md:3,31`; a few unbounded stage-summary lines + `search-log-entry.json:31` "11/11") — non-blocking.

<!-- tool calls: {"ctx_ls": 2, "ctx_read": 14, "read": 3, "bash": 11, "write": 1} -->
