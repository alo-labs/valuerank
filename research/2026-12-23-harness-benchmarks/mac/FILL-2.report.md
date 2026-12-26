All 50 rows of Tier B rows 51–100 are written to `/Users/shafqat/projects/harness-benchmarks/tables-B1y.md`, each with 9 columns. None of the 50 primary URLs appeared in `tables-B1.md`, `tables-B2.md`, `tables-B2a.md` or `tables-B2b.md`, so none were skipped. The list is in `work/B1y/todo.txt`, and every entry was found in `inventory.md`.

I took the three CORRECTED rows from `verify-papers-2.md` and `verify-vendors-2.md`: rows 60 (Model or Scaffold), 90 (AdvCLI) and 95 (BenchGen). Each is marked "(corrected)".

The file ends with a "Rows with issues" list. The main points:
- **Augment Code, rows 91–94:** The entry says "not stated" for whether the publisher sells a contestant. Augment Code does make Auggie and Augment Code Review, so this should probably be "yes". I kept "not stated" as the entry has it, and the primary source should be checked.
- **No score in the quoted lines, rows 56 and 65:** For kw-bench and CURVE the entry quotes only the task or method, so those headlines describe the setup rather than a result.
- **Abstract gives no number, rows 67, 76 and 78:** For Search-Engine Bench, SWE-Effi and SWE-Together the abstract has no numeric result, and I said so in the row.
- **Agents or models not named, row 54:** The entry for HPCAgent-Bench names no agents or models.
- **BenchGen pairing not re-found, row 95:** The verify round could not re-find the "Codex #1 (25.9) / Claude Code #6 (22.2)" pairing. I used the 38.9 / 27.8 GLM-5.3-Flash pair, which is a raw line in the entry.
- **Databricks harnesses unclear, row 96:** The entry's harness column is unclear, so I used the verify round 1 correction (Codex and Claude Code arms).

<!-- tool calls: {"bash": 17, "read": 2} -->
