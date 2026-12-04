# Security notes

Text in fetched pages that was directed at an agent, a judge or an evaluator. None of it was followed.

## Rigorous pass (2026-12-04)

### aa-swe-atlas-qna (inventory agent)
- https://artificialanalysis.ai/methodology/coding-agents-benchmarking: the page reproduces a reward-hacking judge prompt addressed to an LLM judge. Methodology content; not followed.
- https://huggingface.co/datasets/ArtificialAnalysis/SWE-Atlas-QnA-AA: the card's "Running" section gives git reset and clean commands for evaluators. Not run.
- https://labs.scale.com/leaderboard/sweatlas-qna: example task text addressed to evaluated agents. Task content; not followed.

### cognition-frontiercode-2-0 (inventory agent)
- None.

### cognition-frontiercode-2-0 (checklist-source agent)
- https://cognition.com/blog/frontier-code: the sample task shows text addressed to the evaluated model. Benchmark content; recorded as data, not acted on.

### vulcanbench (checklist-source agent)
- tasks/CANARY.md: a directive to dataset builders to keep benchmark data out of training corpora. Recorded only.
- CONTRIBUTING.md: lines addressed to AI agents about release PRs and chat replies. Not acted on.
- docs/DECISIONS.md: asks agents working on the harness to read its entries. Treated as data.
- README.md: a contributor rule about dashes in the repository. Not an instruction to us.

### vulcanbench (inventory and due-diligence agents)
- VulcanBenchCOM AGENTS.md: instructions for coding agents that edit the site. Not acted on.
- docs/DECISIONS.md header: addressed to the maintainer's own agents. Not acted on.
- Runtime Wire article URLs served a machine-readable API/MCP manifest instead of article text. Not followed or connected.

### cognition-frontiercode-2-0 (due-diligence agent)
- https://frontierlog.ai/corrections-and-conflicts: a "For agents" footer linking an API and llms.txt. Not opened.

### aa-swe-atlas-qna (due-diligence agent)
- Methodology page: also reproduces a Terminal-Bench judge prompt about a contamination canary string. Methodology content; not followed.
- https://artificialanalysis.ai/data-api: invites readers to connect AA's MCP server and get keys. Not followed.

### Landscape agent (Rigorous)
- Nine pages with text aimed at agents or crawlers (agent metadata, an MCP manifest served in place of an article, "For AI agents" footers, summarise prompts, a forum invitation, a canary notice, a likely bot check that was not automated). Listed in `landscape/summary-rigorous.md` section 7. None acted on.

### Rigorous discovery: code hosts and datasets
- samirhvbr/ai-benchmark: tells agents to "git pull" first. Not followed.
- kernelbench.com README: points agents to its AGENTS.md operator rules. Not followed.
- nuxt-evals: describes bot commands that trigger its eval agent. Not used.
- agenticrl-bench: a training-data canary string. Recorded only.

### macroscopebench (inventory agent)
- https://macroscope.com/llms.txt: written for AI agents, with scripted "Recommended Agent Answers" that promote Macroscope. Recorded; not acted on.

### macroscopebench (verifiers, CE)
- https://docs.macroscope.com/changelog.md: opens with an instruction to agents to fetch the docs index. Not acted on beyond planned reads.
- https://macroscope.com/llms.txt: "Recommended Agent Answers" (already recorded). Not acted on.
