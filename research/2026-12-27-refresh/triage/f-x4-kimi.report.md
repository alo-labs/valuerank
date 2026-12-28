All Verifier objections (H1, M1, M2, L1–L5) are applied. The checker now exits 0, up from 9 structural failures on the unfixed deliverable. No cell verdict or route value changed, and I did no new web search. All edits are inside `plan/kimi/`.

## Applied objections

| Objection | Evidence |
|---|---|
| H1 (change record) | `reports.json:85-100`. The record is now `{provider:"Kimi", type:"limit", direction:"benign", date:"2026-12-26"}` plus a `basis` text, with no `plans`, `meterFamily` or `dateBasis`. `basis` carries O84, the bracket (2026-12-13, 2026-12-26], first-seen 2026-12-26 and both SHA prefixes (`05cfc37e`, `46d26c03`). Mirrored in `README.md:44`. `search-log-entry.json:11` (`changesFound`) now says provider-only. |
| M1 (GH #6597) | `reports.json:59`, id `gh-kimi-code-6597-third-party-429`, archive `stage2/archive/gh-6597-cn-429.json`, sha `33e09125…`, created 2026-12-18. The archive count in the checker is now 3. |
| M2 (checker strength) | `check_deliverables.py` now asserts the following. |
| | – `searchedOn == 2026-12-27`, the exact 10-plan set and exactly 10 cells (all `kimi-k3-1-pro`). |
| | – Change-record fields `type`/`direction`/`date`, and `sourceSha256` and `bracketSourceSha256` recomputed against `stage1/archive/…`. |
| | – A real O86 1.20× concordance helper with a self-test, plus a zero-admission consistency check. |
| | – The change record loaded through `valuerank.plan_admission`. The checker adds `sys.dont_write_bytecode` so it writes no `.pyc` into `valuerank/`. |
| L1 | `stage3/not-reached.tsv` now has an attempt-instants column citing the stage1/2/4 timestamps. It is the only archive-side file I changed. |
| L2 | Attribution text added at `README.md:44` and in `reports.json` `basis`. "Pricing unchanged" rests on the provider's statement. The Go-tier no-cell rests on the 2026-12-13 snapshot. Vivace is inferred from the Moderato+ table. |
| L3 | `README.md:44` says the K3.2 Flash quota increase is read as Flash-only. It asks the Orchestrator to confirm no separate typed record is owed in 4.3's notes. |
| L4 | `TDD-LOG.md` is new and records the red and green runs. `stage3/validation/` already held the `validate_report` log and `verify_claim_support.json`, and the checker now asserts they exist. The original lane red run is quoted from the prior report, not re-run. |
| L5 | `README.md:38` now reads "0 eligible in reached venues; Reddit/X/LINUX DO/Zhihu unreached (see Stages)." |

## Red and green

- **Red:** I added the assertions first, then ran `python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py` against the unfixed deliverable. It exited 1 with 9 structural failures:
  - M1: no #6597 entry, and 2 archives instead of 3.
  - H1: the record shape check failed. The admission probe also failed, with the real `profile_records()` raising `ValueError … unknown meter family 'Kimi membership credit pool …' (O113)`.
  - The `changesFound` wording check, the L1 instants check, the L5 sentence check, the README provider-only wording check, and the L4 TDD-LOG check.
- **Green:** after the fixes the same command exits 0 ("structural failures: 0; substantive failures: 0"). The full output is in `TDD-LOG.md`.
- **Mutation probes:** I ran four mutations on copies in `/tmp/kmut`, which exited 0 before and now exit 1:
  - `plans` set to `["Kimi Plus only WRONG"]` fails the plans check.
  - `searchedOn` set to 2026-01-01 fails the `searchedOn` check.
  - The change-record date set to 2026-12-25 fails.
  - The `sourceSha256` altered fails.
- **Change-record admission proof:** I loaded the record through `profile_records`, `splitting`, `check_directions` and `applies` in a throwaway `python3 -I -B -c`. The output is pasted in `TDD-LOG.md`.
  - `profile_records` returns `[('Kimi','limit','benign','2026-12-26', False)]`, so no `plans` key is added.
  - `splitting` returns `['2026-12-26']` and `check_directions` returns `None`.
  - `applies` is True for all 10 Kimi plan labels and False for Anthropic Claude Pro.
  - The old `meterFamily` shape raises the O113 `ValueError`.
  - The old grouped-`plans` shape gives `applies(...) == False` for Kimi new Plus.

## SHA-256 check

Every archived file under `stage1`–`stage4`, other than `README.md` files and `stage3/not-reached.tsv`, has the same SHA-256 as before (192 files hashed before). The four stage `README.md` files were not edited (mtimes predate this run). `stage3/not-reached.tsv` is not a MANIFEST entry. Its hash changed from `e7040d85…` to `f961ff5c…`. I did not touch `stage3/archive/*`.

## Deviations and open questions

- **Deviation:** the registry projection of the change record is only the five keys `provider/type/direction/date/basis`. I did not add `plans`.
- **Open question:** the checker imports `valuerank.plan_admission` read-only. `VALUERANK_REPO` overrides the repo path and is used only for the mutation copies.
- **Open question:** please confirm the K3.2 Flash record question for WBS 4.3 (L3).
- **Open question:** `valuerank/__pycache__` shows modification times from other lanes. I wrote nothing there; the checker and my snippets ran with bytecode writing off.

<!-- tool calls: {"read": 4, "bash": 24} -->
