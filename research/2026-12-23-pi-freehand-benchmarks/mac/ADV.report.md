The advice is in `ADVISOR.md` (just under 400 words, plus the required leads and query lists). I found no benchmark of plain Pi against seandavi's pi-freehand. His README and file tree contain none, and the README calls the cost effect on Pi "an open question". Reddit, LinkedIn and X were only seen as search snippets, and I did not check papers or leaderboards.

**Assumptions to fix**
- **Built on Microsoft's Freehand:** pi-freehand's README says it brings that setup to Pi, but without transcript editing. F2's results are therefore related evidence, not Pi `--freehand` results.
- **The switch is not unique:** the npm package `pi-freehand` belongs to xiyanzhou. The one the owner uses is `@seandavi/pi-freehand`. Whamp's port also uses `--freehand`, so every hit needs its owner named.

**Leads the lanes would miss**
- **`SarthakAnil/pi-context-control`:** `ab/RESULTS.md` compares stock Pi with a context-pruning extension, using 3 to 9 runs per arm.
- **`mattbarlow-sg/pi-durable-variations`:** experiments 002 and 003 compare a Pi baseline with its own Freehand version; 003 also includes Microsoft's.
- **`holybaechu/pi-extensions`:** issues 22 and 37 and a benchmark branch compare Pi modes with Microsoft's Freehand.
- **`AnySwarm/anyswarm` issue 387:** this plans a Pi vs Freehand comparison; I did not check for results.
- **Social posts:** nwyin says he replicated the paper's results with his own port. The r/PiCodingAgent threads may also hold small personal tests.

**Traps:** Molin-L's `results.jsonl` is a test fixture, and LevelUpWorldHub's numbers are synthetic. The gardenm benchmark uses "Stock Ultimate" as its baseline, not plain Pi.

**Reporting:** I suggest three separate groups:
1. seandavi's pi-freehand vs plain Pi, probably "none found".
2. Other Freehand-style Pi extensions vs plain Pi.
3. Microsoft's Freehand vs Pi.

I read captures q01 to q03, the only ones there at my last check. The lanes should check for later ones.

<!-- tool calls: {"bash": 15} -->
