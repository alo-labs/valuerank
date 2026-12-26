## Notes for lane F (rows that could not be matched cleanly, or conflicted)

Rows 1–48 were matched to their inventory.md block by primary URL (lines 9282–10805). Rows 49–53 have no inventory.md block; their fields come from d9-gaps.md, which report.md cites for them.

- **Row 2 (Scale SWE-Bench Pro):** the entry gives no publication date, so Date is blank. Conflict kept: prose "23.3%" and "23.1%" versus the current board's "61.50 ± 3.10".
- **Row 8 (Doc2Harness):** the build is the paper's builder harness; the entry says "models compared, harnesses are outputs". Kept as Tier F, scope unclear.
- **Row 18 (Augment) and row 22 (Snyk):** verify-vendors and verify-vendors-2 both mark these CORRECTED (sells contestant: yes), so "(corrected)" is added.
- **Row 23 (Surge AI):** the entry gives two dates (December 18, 2026 on the page; November 3, 2026 in built-in browser capture q01). Both are kept; not resolved.
- **Row 24 (assay-bench):** the entry is an n = 2 smoke run; the author says the full N = 30 runs have not been executed.
- **Row 28 (checkmate):** the inventory numbers (86.7 / 98.3 / 95.8) are not on the current README. verify-community.md (entry 125) marks CORRECTED with README values 86.8 / 97.2 / 95.1 (144 runs); the corrected values are used.
- **Row 33 (kenoodl):** the entry does not name the harness; the sells value is the entry's own "yes — author's own harness".
- **Row 34 (Locus):** harness-track adapters (Claude Code, Codex, Hermes, OpenClaw, OpenAI Agents SDK) are in the entry; the report's row does not list them.
- **Row 40 (past.dev):** verify-community/capture q45 (built-in browser search snippet, not the primary page) reports "Junie on Terra with past.dev did 82% of 600 tasks, and Claude Code on Opus did 81%." That number is not on the primary page I could see in the entry; it is not used as a headline.
- **Row 47 (wondelai):** no primary URL in the entry; the repos audited are not agents, so it is not an agent comparison.
- **Row 48 (Zenn soichiyo):** the entry says Tier D (speed only); kept in F as the report row says.
- **Rows 49–53:** no inventory.md block. Verified against d9-gaps.md blocks (G95, G40, G41, G42, G93). Row 51 (llvm-harness) and row 52 (LangChain) carry "yes" from d9-gaps.md (authors' own tool / own product); row 49, 50 and 53 carry "no".
- **Report rows whose entries say "not stated in lane file — treat as no":** rows 2, 3, 21, 27, 31, 35, 41–46 are written as "not stated", because the entry does not claim a sale. The report had turned this into "no".
- **Inventory Tier F blocks not in the report Tier F table:** Hidden in Plain Sight (2610.37332), Prompt-Induced Waste (2608.01347), What makes a harness a harness (2606.10106), Cursor CursorBench 4.1, Snorkel AI, Sonar, Together AI, Veracode and OpenHands Index. report.md Appendix 1 lists them as "dropped as NOT A COMPARISON", so they are not rows here.
- **Verify files with no entry for a Tier F row:** none; every row above has a verdict line or is marked "not re-checked" in report.md.

## Lookups used (so others do not repeat them)

- `grep -n` on report.md Tier F section (lines 444–503), and inventory.md Tier F section (lines 9282–10805) by `### ` heading and `Primary URL` line.
- Search of inventory.md, d9-gaps.md and verify-*.md for: 2612.22551, 2609.04280, 2603.20075, 2611.07238, "Evidence-Retention", "EvoHarnessBench", "llvm-harness", "Deep Agents", "Waste Your Money", "Sokolov", "Zeng", "Ponytail", "wondelai", "rover-001/checkmate".
- captures/INDEX.txt and captures/*.txt grep for: codeclash, swe-bench-pro, 2609.20804, augmentcode, cline.bot, junie, qodo, snyk, surgehq, assay-bench, andorr, checkmate, contextbench, macroscope, parumezatizu, past.dev, wondelai, token-optimi, soichiyo, fireworks, locus, kenoodl, carpool, NaC-L, mame, 2612.22551, 2609.04280, 2603.20075, 2611.07238, Ponytail, entelligence, 2610.31118, qiita.
- Built-in browser capture used as corroboration only: q45 (past.dev DolphinBench snippet), q20 (past.dev Reddit snippet), q29 (NaC-L repo existence), q01 (Surge date), q56 (Japanese Qiita query results). No capture was cited as the source of a number.
- No network access was used in this pass; all values come from the inventory, d9-gaps, verify and capture files already in this folder.
