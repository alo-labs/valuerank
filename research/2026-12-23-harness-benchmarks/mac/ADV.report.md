I've written the review to `/Users/shafqat/projects/harness-benchmarks/ADVISOR.md` (1,333 words). I opened many of the leads, and each is tagged opened, seen, blocked or guess. I did not audit any benchmark numbers.

**Most important points**
- **Hidden limit:** `skill/researcher.md` tells lanes to stop at about 15 tool calls, and `common.md` does not override it. Check whether any lane stopped early, and cancel the limit in later prompts.
- **GitHub needs its own lane (D8):** a search for "harness benchmark" returns 186 repositories, too many for D4 to cover alongside everything else. Two curated lists should be read first, one with 115 catalogued benchmarks.
- **Gap lane (D9):** once D1–D7 finish, check my leads against their files and send only the misses to D9. The running lanes need no interruption.
- **Evidence tiers:** I suggest six, from same-model harness tests down to tools with no published results, so the report stays readable.
- **Known boards:** several were only checked for Pi and OMP, so their harness lists still need collecting.

**New leads include**
- **Boards:** Sigmabench, PR Arena, Voratiq, LogicStar's "Agents in the Wild" and JetBrains' DPAI Arena.
- **Tests:** HarnessMark, and vendor tests from Surge, Octomind, TestDino, AIMultiple and Endor Labs.
- **Papers:** about a dozen that compare harnesses, plus security studies and GitHub pull-request studies.

**Browser captures:** there are 18 extra queries (q40–q57) and 8 pages that need the built-in browser.

**Main risks for verify and report**
- At least seven unrelated projects are called "harness-bench".
- Many papers reuse the single AIDev dataset, so they should not be counted as separate benchmarks.
- Some boards look empty to curl because they load by script.
- Reddit's JSON search and both Reddit archive services failed when I tried them, so Reddit depends on captures for now.

<!-- tool calls: {"bash": 18} -->
