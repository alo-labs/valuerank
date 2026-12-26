I've rewritten all 53 Tier F rows in `tables-F.md`, with the same header and Checked values as report.md, and an end list of conflicts and exceptions.

Four points for you to check:
- **Sells contestant:** 12 rows that report.md marked "no" now read "not stated", because their entries say "treat as no" without a sale claim. Augment and Snyk now read "yes (corrected)" per the verify files. Row 51 (llvm-harness) conflicts: report.md says "no", while d9-gaps.md says "yes".
- **Checkmate (row 28):** I used the corrected README numbers (97.2 / 95.1 / 86.8, 144 runs), not the inventory's 86.7 / 98.3 / 95.8.
- **Rows 49–53** have no inventory.md block. I took them from d9-gaps.md.

The table passes the mechanical checks (53 rows, 9 cells each, headlines under 25 words, quotes balanced, every number found in its source). Lookups are in `work/F/lookups-and-captures.md`. No network access was used, and nothing was written to `../omp-benchmarks`.

<!-- tool calls: {"bash": 106, "read": 1, "write": 3} -->
