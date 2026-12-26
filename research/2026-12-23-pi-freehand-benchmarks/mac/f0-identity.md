# F0 identity — seandavi/pi-freehand vs plain Pi

Lane F0, executor Pi --freehand / Ember 1.1 max. Working folder /Users/shafqat/projects/pi-freehand-benchmarks.
Rule applied: a Pi-vs-pi-freehand benchmark counts only if a results line names BOTH plain Pi and pi-freehand/--freehand.
Every number below is quoted from its raw source line; no number inferred. Key on URL+owner.

## Repo identity (primary source)
- URL: https://github.com/seandavi/pi-freehand
- gh api repos/seandavi/pi-freehand (read 2026-12-23 workspace time):
  - `"full_name":"seandavi/pi-freehand"`, `"description":"Freehand mode for pi: one bash tool, a minimal prompt, and a meter that rolls up usage from nested pi runs"`
  - `"default_branch":"main"`, `"created_at":"2026-12-05T16:57:48Z"`, `"pushed_at":"2026-12-19T17:32:47Z"`, `"updated_at":"2026-12-21T12:01:40Z"`
  - `"stargazers_count":71,"forks_count":7,"open_issues_count":3`, `"homepage":null`, `"parent":null,"source":null` (not a GitHub fork)
  - license field `"NOASSERTION"` in API, but LICENSE file is MIT (see below).
- Owner profile gh api users/seandavi:
  - `"login":"seandavi","name":"Sean Davis","blog":"https://seandavi.github.io/"`, `"public_repos":513`
  - `"bio":"Software developer, Pediatric oncologist, Cancer researcher, Data scientist and engineer, Community organizer"`

## 1. What --freehand changes vs plain Pi — prompt, tools, loop, context

### How it is switched on (source: src/index.ts, README Quick start)
README quotes:
- `pi --freehand                                   # interactive, Freehand mode`
- `PI_FREEHAND=1 pi                                # same as --freehand; inherited by child processes`
- `pi -e ~/Documents/git/pi-freehand/src/index.ts --freehand` (one-run without installing)

src/index.ts (raw, work/F0/index.ts):
```ts
pi.registerFlag("freehand", {
  description: "FreeHand mode: bash and MCP tools only, a minimal prompt, a meter",
  type: "boolean",
  default: false,
});
```
```ts
active = process.env.PI_FREEHAND === "1" || pi.getFlag("freehand") === true;
if (!active) return;
process.env.PI_FREEHAND = "1"; // children inherit the mode
```
So activation = CLI flag `--freehand` OR env `PI_FREEHAND=1`. It is a pi extension (one extension per README), loaded at session_start; if not active it returns and does nothing: README: `Installed, it does nothing until you turn it on. Requires pi ≥ 1.8 and Node ≥ 22.19.`

### Prompt change
README "What changes" table, raw lines:
> `| System prompt | pi's full prompt: tool guides, guidelines, docs pointers | Freehand's runtime description, adapted (about 130 words), in place of pi's preamble and tool guides |`
> `The prompt replaces only pi's preamble (and with it pi's tool list, rules and docs pointers, and any SYSTEM.md or --system-prompt). pi still adds the rest: AGENTS.md, your skills, the working directory, APPEND_SYSTEM.md, and sections from other extensions such as the list of MCP servers.`
> `Everything else is still pi: sessions, /model, themes, the footer, /session totals, compaction settings and your other extensions' UI. The mode changes what the model sees, not what you see.`

src/prompt.ts (raw):
```
/**
 * The system prompt, adapted from FreeHand's src/freehand/prompt.md
 * (https://github.com/microsoft/FreeHand, MIT, © Microsoft Corporation).
 *
 * Changes from the original: the editable-context paragraph is removed (history stays append-only so the
 * prompt cache survives; see README, "Why no memory editing"), the tool line names the tools the mask
 * left active, and the meter sentence says where the line goes and mentions the budget when one is set.
 */
```
`buildPrompt` returns exactly 3 paragraph blocks joined by blank lines:
1. `"You are a coding agent. You run inside a minimal framework: one loop that sends this conversation to you, executes the tools you call, and appends their results. Nothing else is decided for you. How you approach the task, how you use your context, and so on are all yours to manage. We do not restrict how you complete the task; your goal is to complete it as efficiently and accurately as possible, giving it your best effort."`
2. Tool line: `` `${opts.tools.length === 1 ? "Tool" : "Tools"}: ${opts.tools.join(", ")}.` `` (omitted if no tools; MCP `mcp__*` tools excluded from this line per index.ts comment)
3. `"After each turn the framework appends one line to the last tool result with the turn number, the current context size, tokens and cost so far${opts.budget ? ", the budget left" : ""}, and elapsed time. When the task is done, reply without calling a tool: that reply ends the task, so say what was produced and where."`

Wiring (src/index.ts before_agent_start):
```ts
event.systemPromptOptions.customPrompt = buildPrompt({
  budget: cfg.budgetUsd !== undefined || cfg.budgetTokens !== undefined,
  tools: mask().filter((name) => !name.startsWith("mcp__")),
});
```
Comment: `setting customPrompt (rather than returning systemPrompt) keeps pi's own sections and other extensions'.`

### Tools change (mask, not replacement of pi selection)
README table:
> `| Tools | read, bash, edit, write by default, plus any extension tools | bash and your MCP servers; the model sets its own timeouts and builds whatever else it needs |`

README Tools section raw:
> `Freehand mode is a **mask over pi's tool selection**. pi decides which tools exist and how they reach the model; before each prompt, pi-freehand deactivates every active tool the mask does not keep. It never activates one.`
> `By default the mask keeps bash and MCP: tools named mcp__*, the MCP resource tools, and codemode and tool_search, which are how pi reaches MCP servers that are not declared directly. Without MCP servers that is bash alone.`

src/config.ts raw:
```ts
export const DEFAULT_TOOLS: readonly string[] = ["bash", "mcp__*", "*mcp_resource*", "codemode", "tool_search"];
```
src/index.ts raw:
```ts
/** Deactivate every active tool the mask does not keep; returns the ones left. It never activates a tool. */
function mask(): string[] {
  const before = pi.getActiveTools();
  const kept = before.filter((name) => keeps(cfg.tools, name));
  if (kept.length !== before.length) pi.setActiveTools(kept);
  return kept;
}
```
And in tool_call handler, a call outside mask is blocked:
```ts
if (!keeps(cfg.tools, event.toolName)) {
  return { block: true, reason: `${event.toolName} is outside PI_FREEHAND_TOOLS (${cfg.tools.join(",")}).` };
}
```
Configurable via env `PI_FREEHAND_TOOLS` (README table):
- `PI_FREEHAND_TOOLS=+read,+edit` = default plus those; a non-`+` list replaces default; `*` = pi selection untouched (only prompt+meter change); `bash` = bash only.
- `--tools`, `--exclude-tools`, `--no-mcp` still work and keep last word; mask cannot bring back what they remove.

Version note: v0.1.0 kept bash alone; v0.2.0 (2026-12-05) changed default to keep MCP — CHANGELOG/release raw: `Freehand mode now keeps your MCP servers. It used to leave bash and nothing else.`

### Feedback / meter (loop-visible change, not a new loop)
README table:
> `| Feedback | none in the transcript | a meter line after every turn: turn, context, tokens and cache share, cost, budget, elapsed, depth |`

README example raw:
```text
[meter] turn 7 · ctx 41.2k/200.0k · tokens 233.0k (81% cached) · $0.62 (self $0.41, 2 child runs) · budget $4.38 left · 3m10s
```
(This is an illustrative example in README, NOT a benchmark result — no task/model/run said; do not count as benchmark.)

src/meter.ts `meterLine` builds `[meter] turn …` from turns/context/tokens/cache%/cost/self+children/budget/elapsed/depth. src/index.ts tool_result handler appends it to last tool result of turn:
```ts
if (event.toolCallId === lastToolCallId) {
  ...
  content = [...content, { type: "text" as const, text: line }];
}
```

### Sub-agents / nested runs + usage roll-up (loop extension via bash)
README table:
> `| Sub-agents | through extensions | pi -p "…" from bash; usage comes back up and is counted, at any depth |`
> `| Budget | none | optional dollar and token budgets, reported or enforced, shared with children |`

Mechanism (README "Nested runs" + src/index.ts/marker.ts):
- Down: parent sets `PI_FREEHAND=1`, `PI_FREEHAND_DEPTH=<depth+1>`, remaining budget in env (bash copies process.env).
- Up: child `pi -p` appends `[freehand:usage] {"v":1,...}` to stdout at end, and partial `complete:false` markers to stderr after every turn. Parent parses markers in bash output, keeps newest per child id, replaces with `[child run] 10.2k tokens · $0.00 · 2 turns` style summary, adds delta via `pi.appendUsage({ kind: "freehand-child" })`.
- Each child report carries its own plus its children's, so totals roll up without double counting.
- Budgets: `PI_FREEHAND_BUDGET_USD`, `PI_FREEHAND_BUDGET_TOKENS`, optional hard enforcement `PI_FREEHAND_BUDGET_HARD=1` (refuses tool calls when spent — checked in tool_call handler); `PI_FREEHAND_MAX_DEPTH` refuses tools deeper than limit; `PI_FREEHAND_PRICE_AS=provider/id` prices zero-rate models as estimate.

### Context handling — explicitly NOT editable memory (key difference from Microsoft Freehand)
README raw:
> `It keeps the shell and the meter, lets your MCP servers through, and leaves out Freehand's editable transcript (the model pruning its own context), partly to keep the prompt cache intact`
> Differences table: `| Context | the model edits its own transcript file | left out (append-only history, see below); pi's compaction applies. To match Freehand's default, set "compaction": { "enabled": false } in ~/.pi/agent/settings.json |`
> `Freehand lets the model rewrite its own transcript. pi-freehand deliberately keeps history append-only, and the prompt cache is a large part of why. Providers cache the prompt as a prefix: each turn that only appends re-reads the earlier conversation from cache, at a fraction of the input price (5% for Claude Opus 5.5 and Sonnet 5.5, 10% for Haiku 5.5, in pi's catalog).`

src/index.ts header raw:
```
 * This version keeps the shell and the meter. Editable memory is left out on purpose: rewriting earlier turns
 * changes the prompt prefix and throws away the provider's prompt cache from the edit onward (see README).
```

### Loop itself
No replacement agent loop found in source read: extension hooks pi events (`session_start`, `before_agent_start`, `message_end`, `tool_call`, `tool_result`, `session_shutdown`). README: `Everything else is still pi: sessions, /model, themes, the footer, /session totals, compaction settings and your other extensions' UI.` Model decides approach/tools/sub-runs from bash; framework loop described in prompt is pi's existing loop.

### Frontier-model restriction (author warning, quoted)
README [!IMPORTANT]:
> `Use it only with high-end frontier models (for example Claude Opus 5.5, GPT-6-astra or Gemini 4 Carbon). Freehand mode takes away the prompt guidance and the specialized tools that smaller models lean on, and leaves every decision to the model. In the Freehand paper, conventional harnesses beat it with lower-tier models such as Claude Sonnet 5.5 and GPT-6 Sol, and the same should be expected here. For any other model, run pi without --freehand.`
(Note model names are as written in README at fetch time; quoted verbatim, not endorsed as real-world catalog claims.)

## 1b. Other names / npm / CLI / spellings
- GitHub repo: `seandavi/pi-freehand` — https://github.com/seandavi/pi-freehand
- npm (scoped, this author): `@seandavi/pi-freehand` — package.json `"name": "@seandavi/pi-freehand"`, `"version": "0.2.0"`. Install: `pi install npm:@seandavi/pi-freehand`
- npm registry (curl https://registry.npmjs.org/@seandavi%2Fpi-freehand): name `@seandavi/pi-freehand`, dist-tags `{'latest': '0.2.0'}`, versions `['0.0.0-stage', '0.1.0', '0.2.0']`, description `FreeHand mode for pi: bash and MCP tools only, a minimal prompt, and a meter that rolls up usage from nested pi runs.`
- npm web page https://www.npmjs.com/package/@seandavi/pi-freehand returned HTTP 403 to curl (bot wall) — registry API is the readable source; 403 recorded, not bypassed.
- CLI switch: `--freehand` (boolean pi flag registered by extension); env equivalent `PI_FREEHAND=1`. No separate CLI binary name in package.json (`"pi": {"extensions": ["./src/index.ts"]}`); consumed as pi package/extension.
- Title style: README `<h1 align="center">pi-freehand</h1>`; description tagline `A Freehand mode for pi`. Title-case in prose: "Freehand mode", "FreeHand mode" (flag description uses `FreeHand`). package.json description uses `FreeHand mode for pi`.
- Capitalisation variants to search (per brief): `pi-freehand`, `pi freehand`, `freehand mode`, `--freehand`.
- DISTINCT same-named package (do not confuse): unscoped npm `pi-freehand` by a different author.
  README raw: `> The unscoped npm package [pi-freehand](https://www.npmjs.com/package/pi-freehand) is a different, independent Freehand port by [@xiyanzhou](https://github.com/xiyanzhou/pi-freehand), which implements the editable transcript. Both register --freehand, so install one or the other, not both.`
  CHANGELOG v0.1.0 raw: `Published on npm as @seandavi/pi-freehand (the unscoped pi-freehand is an unrelated package).`
  npm registry (curl https://registry.npmjs.org/pi-freehand): name `pi-freehand`, description `Freehand mode for Pi — minimalist general-purpose prompt, single bash tool, append-only JSONL editable transcript, and compact cache-aware meter.`, dist-tags `{'latest': '0.1.0'}`, versions `['0.1.0']`, repository `git+https://github.com/xiyanzhou/pi-freehand.git`. Web page also HTTP 403 to curl.
  => Key on URL+owner: `seandavi/pi-freehand` / `@seandavi/pi-freehand` ≠ `xiyanzhou/pi-freehand` / unscoped `pi-freehand`. Any benchmark must say which owner/package it used; a bare "pi-freehand" line is ambiguous unless owner/url given.

## 1c. Link to Microsoft FreeHand? YES — adapted/inspired, not a fork/copy of the harness
Primary lines:
- README: `[Freehand](https://github.com/microsoft/FreeHand) (Microsoft Research) is an agent harness built on one rule: give the model a shell, its own memory, and a meter, and let it decide everything else. Its paper, Freehand: The Bitter Lesson Comes to Agent Harnesses (https://arxiv.org/abs/2612.02442), reports that with frontier models this beats harnesses that ship long prompts and dozens of tools, on score and on cost.`
- README: `` `pi-freehand` brings that setup to pi as an extension you can switch on per run. ``
- README badge: `<a href="https://microsoft.github.io/FreeHand/"><img alt="Freehand project page" ... inspired_by-Freehand>` and arXiv badge `arXiv 2612.02442`.
- README figure caption raw: `<sub>Figure from <a href="https://github.com/microsoft/FreeHand">microsoft/FreeHand</a> (MIT, © Microsoft Corporation). pi-freehand turns pi from the left side into most of the right side.</sub>` with alt text stating left side includes Pi among mainstream harnesses.
- README "Differences from Freehand" table: Prompt row — `The same text, minus the editable-context paragraph`; Context row — editable transcript left out (above).
- README Credits raw: `The design, the prompt and the overview figure come from Freehand (https://github.com/microsoft/FreeHand) by Zeng, … (Microsoft Research), released under the MIT license.` + bibtex citation to arXiv:2612.02442 (title `Freehand: The Bitter Lesson Comes to Agent Harnesses`, year 2026 as written).
- README disclaimer raw: `pi-freehand is an independent project. It is not affiliated with or endorsed by Microsoft or the pi authors. Freehand is used here only to name the work this project follows.`
- LICENSE second notice raw: `src/prompt.ts adapts the system prompt from Freehand (https://github.com/microsoft/FreeHand, src/freehand/prompt.md), which is distributed under MIT … Copyright (c) Microsoft Corporation.` First notice: `Copyright (c) 2026 Sean Davis`.
- src/prompt.ts header (quoted in §1) and src/index.ts header: `After FreeHand (Microsoft Research, MIT): "give the model a shell, its own memory, and a meter, and let it decide everything else." https://github.com/microsoft/FreeHand`
- GitHub API: `"parent":null,"source":null` — repo is NOT a GitHub fork of microsoft/FreeHand; it is an independent pi extension implementing/adapting that design, deliberately omitting editable transcript.
Conclusion: port/adaptation of the *idea/prompt* to Pi, not a code fork of Microsoft's harness. No line found claiming it IS Microsoft Freehand itself.

## 2. Does author/repo publish ANY Pi vs pi-freehand benchmark/measurement?
**Answer for seandavi/pi-freehand itself: NO benchmark comparing plain Pi vs Pi --freehand was found in the repo, releases, issues/PRs, commits, docs, author blog/projects, or pi.dev package page as read via API/raw/curl. Confidence: high for those sources listed.**
Method note: full tree of main (gh api git/trees?recursive=1) contains only: src/{index,config,tally,pricing,marker,meter,prompt}.ts, test/{units,extension}.test.ts + fake-pi.ts, scripts/smoke.sh, docs/assets/rollup.svg, README/CHANGELOG/CONTRIBUTING/SECURITY/AGENTS/LICENSE, CI workflow. **No bench/, eval/, results/, experiments/ folder exists.** Word `benchmark` does not occur in README/CHANGELOG/commits (grep of fetched files: "no benchmark word in fetched files").

Every number in repo docs, with context — none is a Pi-vs-freehand results line:
1. Microsoft paper paraphrase (NOT seandavi's own run): README raw: `Its paper, Freehand: The Bitter Lesson Comes to Agent Harnesses (https://arxiv.org/abs/2612.02442), reports that with frontier models this beats harnesses that ship long prompts and dozens of tools, on score and on cost.` No numbers quoted there; subject is Microsoft Freehand vs other harnesses generally, not `pi --freehand` vs plain pi measured by seandavi. (F2 lane covers primary Microsoft numbers; built-in capture q01 AI-overview numbers are secondary and conflict-prone — see Captures.)
2. Illustrative meter example (format demo, no task/model): `[meter] turn 7 · ctx 41.2k/200.0k · tokens 233.0k (81% cached) · $0.62 (self $0.41, 2 child runs) · budget $4.38 left · 3m10s`
3. Illustrative marker example: `[freehand:usage] {"v":1,"id":"…","provider":"anthropic","model":"claude-haiku-5-5","turns":2,"depth":1,"complete":true,"input":10,"output":171,"cacheRead":6863,"cacheWrite":3118,"tokens":10162,"cost":0.00054,"costMode":"known"}` and summaries `[child run] 10.2k tokens · $0.00 · 2 turns` / `[child run (cut short)] 48.0k tokens · $0.31 · 9 turns`
4. Illustrative estimate: `Shown as an estimate: ≈$0.42` (PI_FREEHAND_PRICE_AS explanation).
5. Prompt-cache catalog prices (pi catalog, not a run): `5% for Claude Opus 5.5 and Sonnet 5.5, 10% for Haiku 5.5` cache-read; `1.25× the input price` cache-write.
6. Size claims: `about 130 words` (adapted prompt; capture q06 snippet says `135-word prompt` from tree page — conflict/recorded: README fetched raw says 130, DuckDuckGo capture of tree heading says 135; trust raw README/Prompt source, note discrepancy); alt text `20+ preset tools` (mainstream) vs `under 200 words and one bash tool` (Freehand).
7. Smoke test (single-arm plumbing check, NOT a comparison): scripts/smoke.sh raw purpose: `Live end-to-end check: a FreeHand parent runs a FreeHand child through bash, and the child's usage must come back as a "[child run]" line. Uses a real model, so it costs a little. Not run in CI.` Prompt: child `pi -ne -e $ext … -p 'Reply with the single word: pong'`, parent must reply with [child run] line. Pass = marker/roll-up present; no plain-Pi arm, no score/cost comparison published.
8. PR #4 evidence (contributor mraad, open, NOT author, NOT Pi-vs-freehand): raw: `scripts/smoke-codemode.sh: fails on main ("a child marker leaked into the final answer") and passes on this branch with azure-gw/gpt-6.2-sol (cost n/a provider), with google/gemini-flash-latest (meter $0.03 (self $0.02, 1 child run))` and `just check: typecheck, lint, 46 tests.` — a bug-fix smoke result for codemode marker handling in freehand mode only; no plain Pi arm.
9. PR #3 (author, v0.2.0): raw: `just check: 42 tests pass.` + live checks listed (tool mask variants, MCP stdio server) — verification of masking, no benchmark scores.
10. Issue #6 (lwaldron, open): env-leak bug report; no benchmark numbers (workaround only).

Negative searches specifically: commits (8 commits, 2026-12-05, messages all feature/docs/publish — listed in work/F0/commits.txt), releases v0.1.0/v0.2.0 bodies (feature lists, no results), issues/PRs #1–#6 (above), discussions disabled (`hasDiscussionsEnabled:false`), wiki: repo `has_wiki:true` in API field check but https://github.com/seandavi/pi-freehand/wiki curl returned 302 (redirect to GitHub wiki landing; no wiki pages fetched — treat as no content found, see Leads). Author blog: seandavi.github.io redirects to seandavis.net; blog tree contains no freehand post (only projects/pi-freehand.yaml, below); homepage links only to GitHub repo. pi.dev package page (curl HTTP 200, 118181 bytes): grep benchmark count 0.
**Publisher classification: author-published test = NONE found. The only author-adjacent public post surfaced in captures is LinkedIn (see §4) — its capture snippet shows a chart title but no readable Pi-vs-freehand numbers line; do not count without primary numbers.**

## 3. Forks, code search, npm — results found there
### Forks (gh api repos/seandavi/pi-freehand/forks, count=7)
Raw list: `mraad/pi-freehand`, `blyzer/pi-freehand`, `j3hn/pi-freehand`, `BPDEVCloud/pi-freehand`, `pellera9/pi-freehand`, `Jibbscript/pi-freehand`, `jasonpaulso/pi-freehand` (URLs https://github.com/<owner>/pi-freehand). Spot-checked mraad (fork=true, parent=seandavi/pi-freehand, pushed 2026-12-14, source of open PR #4), blyzer, j3hn + remaining four tree searches: **no bench/eval/results/experiment paths in any fork tree checked**. Forks are copies, not independent benchmarks.
### npm
- Scoped `@seandavi/pi-freehand`: registry API §1b (0.2.0 latest). No benchmark data in registry metadata (description/readme = repo README).
- Unscoped `pi-freehand` (xiyanzhou): registry API §1b — distinct package, editable transcript. Its presence means bare "pi-freehand" mentions MUST be disambiguated by owner/url.
- npm.io / npmjs web: captures q01/q05/q06 list npm.io pages (health report / listings only); direct curl to www.npmjs.com = HTTP 403 (recorded).
### gh search
- `gh search repos pi-freehand --limit 30` (key on owner): seandavi (71★ per repo API at fetch), xiyanzhou/pi-freehand (`Microsoft Research's Freehand harness mode for Pi coding agent.`, 9 stars, created 2026-12-03), nwyin/pi-freehand (`Minimal, scaled-up FreeHand agent harness built on @earendil-works/pi-ai and @earendil-works/pi-tui`, 3 stars), plus many other distinct variants: lizhian/pi-context-freehand, eduardobrito21/pi-freehand, eleqtrizit/pi-freehand, hewliyang/pi-freehand, Whamp/pi-freehand, Molin-L/pi-freehand-ext, gfgghgftgffg/amox-pi-freehand (via captures), fl4p/harness-benchmarks (description mentions Pi vs FreeHand — that is Microsoft Freehand harness-benchmarks thread, F2/other lanes, NOT seandavi pi-freehand; do not conflate). Full JSON in work/F0/search-repos-pi-freehand.json.
- `gh search code "seandavi/pi-freehand"` (20): hits only inside seandavi repo itself + shaftoe/awesome-pi-coding-agent entries (directory listings, no results). No external benchmark repo referencing seandavi by that string in first 20.
- `gh search code "pi-freehand"` (20): evaluations/pi-freehand.md in mattbutlerengineering/ai-tooling, JPFrancoia/skills_and_commands docs/plans, Whamp, gfgghgftgffg/amox, darkrei08 evaluation doc for seandavi — these are OTHER pi-freehand variants/evaluations of other implementations; F1 lane must verify owner/package before counting any as seandavi. Not read as seandavi benchmarks here (out of F0 scope except identity warning).
- `gh search code "freehand benchmark"` (15, sparingly): no seandavi hit; hits were other projects (hermes-freehand bench/, octobench, etc.).
### Other spellings/variants found (identity disambiguation list)
`@seandavi/pi-freehand` (this lane), unscoped `pi-freehand` (xiyanzhou), `nwyin/pi-freehand`, `@gfgghgftgffg/amox-pi-freehand` (capture q01: `model-directed context editing and review`), `lizhian/pi-context-freehand`, `Whamp/pi-freehand`, `eleqtrizit/pi-freehand`, `lavilao/pi-nushell` (`Adapted from pi-freehand.` — adapted-from credit, not a benchmark). Captures q05/q06 also surface gist `shafqatevo` Ember paired benchmark — that names seandavi 0.2.0 explicitly; it is an independent run (not author repo), details for F1: capture lines: `Ran local Pi 1.9.0 with the seandavi/pi-freehand extension at version 0.2.0. Both arms used Ember 1.1 Max with --thinking max` (q06) — primary numbers must be read by F1 from gist itself, not from search snippet.

## 4. Author's other repos / blog — Pi vs pi-freehand post?
- Profile: gh api users/seandavi → blog `https://seandavi.github.io/`, 513 public repos.
- `gh api users/seandavi/repos?per_page=100&sort=updated` filtered pi/freehand/harness/bench: only `seandavi/pi-freehand` matches freehand; other pi repos `seandavi/pi-crucible`, `seandavi/bioc-harnesses`, `seandavi/pi-discord-remote`, `seandavi/commonplace` (from `gh search repos --owner seandavi pi`) — none named/described as a pi-freehand benchmark. No bench repo under author found.
- `gh search code freehand --owner seandavi` (20): all hits inside seandavi/pi-freehand itself PLUS `seandavi/seandavis-net/src/content/projects/pi-freehand.yaml` and github-stats data file. No evaluation file under author.
- Blog source repo `seandavi/seandavis-net` (default main, pushed 2026-12-18): recursive tree has `src/content/blog/` (posts up to commonplace etc.) with **no freehand/pi-freehand post** (grep tree: only `src/content/projects/pi-freehand.yaml` matches). Project yaml raw:
```yaml
name: 'pi-freehand'
description: 'A minimal mode for the pi coding agent: one bash tool, a short prompt, and a meter that rolls up usage from nested runs.'
url: https://github.com/seandavi/pi-freehand
linkLabel: GitHub
home: GitHub
role: created
program: agents
kind: tool
featured: true
order: 20
repos: [seandavi/pi-freehand]
```
- Live blog: curl https://seandavi.github.io/ → redirect stub `Moved to seandavis.net` (canonical https://seandavis.net/). curl https://seandavis.net/ HTTP 200 (13153 bytes): only pi-freehand mentions are project links to https://github.com/seandavi/pi-freehand (picks list + projects). Guessed URL https://seandavis.net/projects/pi-freehand/ → HTTP 404 (projects are /projects#agents anchors, not per-project pages). Blog therefore publishes NO Pi-vs-freehand comparison post found.
- **Independent qualifying benchmark found via captures (not author): gist p05-1 (owner's own account) — see Captures section for full both-arms lines. This proves the *author* published none in-repo while an independent paired test exists externally.**
- LinkedIn (capture-only lead, author-published but numbers not in capture text): captures q01–q04 repeatedly list `Replicate Microsoft Freehand with pi Extension | LinkedIn, Sean Davis` with snippet (q02): `benchmark scores for common agent harnesses with Claude Opus 5.5. The Freehand harness performs quite well. The @seandavi/pi-freehand …` and (q03): `freehand then pi --freehand. Impact of using the Freehand Harness relative to other harnesses with Claude Opus 5.5.` This *may* republish Microsoft-paper chart (Freehand vs common harnesses incl. Pi) rather than a new seandavi pi-vs-pi-freehand run — capture text does not contain a readable both-arms results line, LinkedIn was not opened via curl in F0 (login wall risk; do not bypass). Record as **lead for F1/Mac captures (pNN), not counted as a benchmark in F0**. Publisher would be author (Sean Davis) if confirmed.
- Reddit lead (independent, capture-only): `pi-freehand: a pi extension implementing Microsoft's Freehand harness · r/PiCodingAgent` (author thread per q01: `Subagent budget accounting (creator, r/PiCodingAgent thread)`) and `Has anyone ran freehand alongside Pi?` (independent user). Capture snippets contain no both-arms numbers; F1 to read primaries.


## Captures read (built-in browser capture — every capture present at final check)
All capture files present when re-checked near end were read in full. Source label for each: **built-in browser capture**.
- captures/q01.txt (Google `"pi-freehand"`): AI-overview + results. Identity lines: `@seandavi/pi-freehand: npm/GitHub extension implementing Freehand mode for Pi (bash and MCP tools, minimal prompt, rolled-up usage accounting across nested pi -p runs).` and `Install via pi install npm:@seandavi/pi-freehand, then start with pi --freehand.` Also surfaces distinct variant `@gfgghgftgffg/amox-pi-freehand`. **Conflict warning:** its AI-overview Microsoft numbers (`averaged +5.1 pp over first-party harnesses at 49% lower cost` and `$3.41/task vs. $6.48 … and $4.59 for baseline Pi`, marked `[AI overview text; AI can make mistakes]`) CONFLICT with q02/q03 snippet numbers for the same paper (`+2.7 pp (95% CI [+0.9, +4.5] pp, p < 0.001; micro-averaged +1.9 pp`). Recorded as conflict; F0 does not count either as a seandavi pi-vs-pi-freehand result (subject is Microsoft Freehand). Confidence: low for AI-overview numbers.
- captures/q02.txt (Google `"pi-freehand" benchmark`): results incl. Reddit creator thread, LinkedIn Sean Davis post (see §4), arXiv snippet above, X nwyin claim `pi-freehand is a more freehand on top of @pidotdev in local experiments, i'm also observing the reported reduced token usage, without loss in capabilities.` (nwyin variant, independent, no numbers in snippet — not seandavi, not counted here).
- captures/q03.txt (Google `"pi --freehand"`): LinkedIn snippet `freehand then pi --freehand. Impact of using the Freehand Harness relative to other harnesses with Claude Opus 5.5.`; npm.io listings; no numeric both-arms line in snippet.
- captures/q04.txt (Google `seandavi pi-freehand`): AI overview accurately summarises seandavi identity (bash+MCP, minus editable transcript, frontier-only, collision with xiyanzhou unscoped) — consistent with primary README; LinkedIn + Reddit creator thread listed.
- captures/q05.txt (Bing `"pi-freehand"`, `2,680 results`): lists pi.dev/packages/pi-freehand (unscoped/xiyanzhou description `append-only JSONL editable transcript`), seandavi and xiyanzhou repos, `@gfgghgftgffg/amox-pi-freehand`, and gist lead: `Ember 1.1 Max on Pi: paired Freehand benchmark (December 2026) — Ran local Pi 1.9.0 with the seandavi/pi-freehand extension at version 0.2.0. Both arms used Ember 1.1 Max with --thinking max`.
- captures/q06.txt (DuckDuckGo `"pi-freehand"`): same gist lead with `same Google promo backend pinned through OmniRoute`; snippet conflict noted in §2 (`135-word prompt` tree heading vs README `130-word`). Also RepoRanking description consistent with README.
- captures/p05-1.txt (built-in browser capture of https://gist.github.com/shafqatevo/2bd23d4204138bc7af34d7069da5d559 — "[Gist by shafqatevo (the owner's own account)]"): **This IS a qualifying Pi vs Pi --freehand benchmark for F0 identity purposes (independent, not author-published): a results line names BOTH plain Pi and Pi --freehand, both arms seandavi/pi-freehand 0.2.0 vs plain Pi 1.9.0, same model per pair.** Recorded here in full because F0 must show author-vs-independent separation; Orchestrator/F1 to verify against gist primary (F0 read it only as built-in browser capture, not curl — confidence medium-high for numbers as captured, needs primary re-read):
  - Who/date: gist author shafqatevo (owner's own account per capture header), dated `December 14, 2026` (paired part), `December 15, 2026` (extensions). NOT seandavi/Sean Davis → **independent**.
  - Task set/size: 2 tasks x 1 run per arm (paired replay) + extensions on same tasks + separate AIRBench section (6 runs). Logged size: small personal test (2 tasks).
  - Raw results lines (quoted): `Silver Bullet: remove a retired runtime across code, hooks, and tests | 5,854,851 tokens · 55 requests · 12m 18s | 2,819,269 tokens · 46 requests · 12m 27s | Both passed 30/30 checks.` (columns Plain Pi | Pi --freehand); `WhatsApp: implement read-only search… | 1,767,586 tokens · 39 requests · 6m 32s | 1,670,639 tokens · 36 requests · 5m 54s | Both failed the acceptance gate.`
  - Summary raw lines: `Freehand used 51.8% fewer observed tokens on a multi-file runtime migration that passed the same 30 checks in both modes.`; `Across the two scored tasks, each mode delivered one accepted result. Freehand used 4,489,908 observed tokens versus 7,622,437 for plain Pi, a 41.1% reduction for this two-task sample.`
  - Model same? **Yes** per pair: raw: `Both arms used Ember 1.1 Max with --thinking max and the same Google promo backend pinned through OmniRoute. Plain Pi had its normal shell and file tools. Freehand used the shell tool.` and `Ran local Pi 1.9.0 with the seandavi/pi-freehand extension at version 0.2.0.`
  - AIRBench lines (same gist, later section — also names both plain Pi and Freehand configs): `Ember 1.1 Max | Plain Pi | 44/49 (90%) | 17/19 | 25m 49s | 7,903,623 | $0.07803` vs `Ember 1.1 Max | Bash-only Freehand | 46/49 (94%) | 17/19 | 27m 26s | 15,503,192 | $0.19704` and `Freehand + native read | 43/49 (88%) | … | $0.09708`; config raw: `Pi 1.9.0 with pi-freehand 0.2.0. Bash-only Freehand exposed bash. Freehand with native read used PI_FREEHAND_TOOLS=bash,read. Plain Pi exposed bash, read, edit, and write.`
  - Cost caveat raw: `These are token counts, including cache reads, and do not estimate charges.` (paired part); AIRBench costs are `API-rate equivalents` at stated rates. How read: built-in browser capture p05-1. Confidence: medium-high (capture verbatim tables; primary gist re-read still required by Orchestrator/F1).
  - Identity value: confirms seandavi 0.2.0 `--freehand` = bash-only arm in that run (`Freehand used the shell tool`, `Bash-only Freehand exposed bash`) consistent with §1.
- captures/p05-2.txt (https://codingagents.directory/compare/pi-vs-freehand): Pi vs **Microsoft** Freehand feature comparison, explicitly `[No benchmark numbers on this page.]` — not a pi-freehand benchmark, not counted. Useful identity check: `Freehand, from Microsoft, goes further toward minimalism: about a 200-word runtime prompt, a single bash tool, and the model in control of its own context.` (distinct from seandavi's append-only variant).
- captures/p05-3.txt (built-in browser capture of https://igumnoff.com/ai/llm/agents/developer-tools/2026/12/15/ai-harnesses-local-llms.html): compares **Microsoft FreeHand (not pi-freehand)** with Pi/OMP for local LLMs; `[Blog post; … No pass-rate benchmark.]` Numeric lines quoted in capture (`Pi uses only about 4K tokens at the start`, FreeHand `uses just 1.4K tokens!`) are startup-context impressions, not both-arms results — **not counted** as Pi vs pi-freehand benchmark. Identity value: confirms subject is Microsoft FreeHand, distinct from seandavi extension.
- captures/q07.txt (built-in browser capture, Google `"freehand" "pi coding agent" benchmark`): AI-overview Microsoft-paper numbers only (`averaging 63.2% vs. 59.3% at $3.23 vs. $4.49 per task`, marked `[AI overview; unverified]`) — subject is Microsoft Freehand vs Pi in the paper, **not** seandavi pi-freehand; conflicts with q01 overview numbers (recorded as conflict, F2 to verify from arXiv primary). No seandavi both-arms line.
- captures/q08.txt (built-in browser capture, https://x.com/search?q=pi-freehand&f=live): `LOGIN WALL: redirected to https://x.com/i/jf/onboarding/web?redirect_after_login=... (mode=login). No visible text; not signed in, not clicked past.` — lead not openable without sign-in; recorded in (a).
- captures/q09.txt (built-in browser capture, https://www.reddit.com/search/?q=pi-freehand): `BLOCKED: the built-in browser refused reddit.com ("Claude cannot access this site"). Not retried, no other route used.` — Reddit primaries not openable this way; recorded in (a).
- captures/q10.txt (built-in browser capture, captured 2026-12-23 via https://github.com/seandavi/pi-freehand repo page incl. README): helper summary states `Repo: 71 stars, 7 forks, 1 issue, 2 PRs, 8 commits, releases v0.2.0 latest (2 total).` and `BENCHMARK CONTENT: NONE. README contains no plain-Pi vs --freehand numbers.` — independent confirmation of §2 negative, consistent with F0 API reads (open_issues_count=3 in API includes PRs; page badges differ by counting).
- captures/q11.txt (built-in browser capture, https://huggingface.co/spaces/joelniklaus/harness-leaderboard -> harness-hub/harness-leaderboard): `FREEHAND: 0 occurrences of "freehand" in the full 54k-char page text. No Freehand / pi --freehand row.` Pi (plain v1.2.0) row only — **not** a Pi vs pi-freehand comparison; recorded as negative for this board.
- captures/INDEX.txt: absent at final check (`no INDEX.txt` from ls/cat) — Mac helper had not written it; F0 read every capture file present (q01–q06, p05-1–p05-3) regardless.

## (a) Leads could not open, exact errors (exact text preserved)
1. https://www.npmjs.com/package/@seandavi/pi-freehand — curl HTTP 403 (also unscoped https://www.npmjs.com/package/pi-freehand — HTTP 403). Workaround used: npm registry API JSON (readable). No login attempted, no bypass.
2. GraphQL discussions first attempt: `Field 'discussions' doesn't exist on type 'Query'` + `gh: Field 'discussions' doesn't exist on type 'Query'` — corrected query `{ repository{ hasDiscussionsEnabled discussionCategories } }` succeeded: `hasDiscussionsEnabled:false`.
3. https://github.com/seandavi/pi-freehand/wiki — curl HTTP 302 redirect (to GitHub wiki landing); no wiki pages retrieved. Repo API `has_wiki:true` field-check only; treat wiki as empty/unread, not as evidence of benchmarks.
4. gh api repos/seandavi/seandavi.github.io/git/trees/main?recursive=1 — `{"message":"Not Found","status":"404"}` (default branch is `master`, not `main`); blog content instead read via seandavis-net repo + live seandavis.net curl.
5. gh api repos/seandavi/pi-freehand/pages — `{"message":"Not Found","status":"404"}` (no GitHub Pages site for pi-freehand repo).
6. Guessed https://seandavis.net/projects/pi-freehand/ — HTTP 404 (project pages are anchors on /projects; confirmed via homepage hrefs).
7. `gh search repos "user:seandavi pi"` / `"user:seandavi freehand"` — `Invalid search query "user:\"seandavi pi\". The listed users and repositories cannot be searched either because the resources do not exist or you do not have permission to view them.` — replaced with `gh search repos --owner seandavi pi` + users/seandavi/repos API.
8. LinkedIn post `Replicate Microsoft Freehand with pi Extension` (Sean Davis) — NOT opened via curl in F0 (expected login wall; per rules do not sign in / bypass). Evidence limited to built-in browser capture snippets q01–q04. **Lead for F1/Mac pNN capture.**
9. Reddit r/PiCodingAgent threads (creator + `Has anyone ran freehand alongside Pi?`) and X nwyin post — capture snippets only in F0; primaries are F1 scope. No error encountered (not attempted via curl).
10. captures/INDEX.txt — absent at final check (see Captures); all capture files present were read directly. Final capture sweep (q10 repo page, q11 leaderboard) done after first (a)/(b) draft and folded in here.
11. X search https://x.com/search?q=pi-freehand&f=live (capture q08): `LOGIN WALL: redirected to https://x.com/i/jf/onboarding/web?redirect_after_login=... (mode=login). No visible text; not signed in, not clicked past.`
12. Reddit search https://www.reddit.com/search/?q=pi-freehand (capture q09): `BLOCKED: the built-in browser refused reddit.com ("Claude cannot access this site"). Not retried, no other route used.`
No network-error retries were needed (no curl timeouts/rate-limit errors encountered besides the 403/404/302 above, which are recorded as-is).

## (b) Every query/API used
Local/workspace:
- `ls -la`, `cat PLAN.md`, `cat MAC-BRIEF.md`; `ls/cat captures/` (re-checked at start, mid-run, near end); `mkdir -p work/F0 captures`; read-only `ls/grep -l seandavi ../harness-benchmarks/*.md ../omp-benchmarks/*.md` (other threads: names only, no writes, no runs touched).
GitHub API via gh (all read-only, generic environment):
- `gh api repos/seandavi/pi-freehand`; `gh api users/seandavi`
- `gh api repos/seandavi/pi-freehand/readme` (raw accept header); `gh api repos/seandavi/pi-freehand/contents` (root + docs); `gh api repos/seandavi/pi-freehand/git/trees/main?recursive=1`
- Raw contents: `package.json`, `CHANGELOG.md`, `AGENTS.md`, `LICENSE`, `SECURITY.md`, `CONTRIBUTING.md`, `scripts/smoke.sh`, `src/index.ts`, `src/prompt.ts`, `src/config.ts`, `src/meter.ts`, `src/marker.ts`
- `gh api repos/seandavi/pi-freehand/commits?per_page=100`; `/releases`; `/releases/tags/v0.1.0`; `/releases/tags/v0.2.0`; `/tags`
- `gh api repos/seandavi/pi-freehand/issues?state=all&per_page=100`; `/issues/6`, `/issues/5`, `/issues/4`, `/issues/3`; `/pulls/4`, `/pulls/3`; `/pulls/4/files`; `/issues/4/comments`
- `gh api repos/seandavi/pi-freehand/forks` (x2); fork checks: `gh api repos/<mraad|blyzer|j3hn|BPDEVCloud|pellera9|Jibbscript|jasonpaulso>/pi-freehand` + their `git/trees/main?recursive=1` filtered bench/eval/result
- `gh api graphql` discussions (failed v1 + corrected v2 hasDiscussionsEnabled); `gh api repos/seandavi/pi-freehand/pages` (404)
- `gh api users/seandavi/repos?per_page=100&sort=updated`; `gh api repos/seandavi/seandavis-net` (+ `git/trees/main?recursive=1`); `gh api repos/seandavi/seandavis-net/contents/src/content/projects/pi-freehand.yaml` (raw); `gh api repos/seandavi/seandavi.github.io` (+ failed tree main)
- `gh api repos/xiyanzhou/pi-freehand`; `gh api repos/nwyin/pi-freehand` (variant disambiguation)
GitHub search via gh (sparingly, with sleeps between):
- `gh search repos pi-freehand --limit 30`
- `gh search code "seandavi/pi-freehand" --limit 20`; `gh search code "pi-freehand" --limit 20`; `gh search code "freehand benchmark" --limit 15`; `gh search code freehand --owner seandavi --limit 20`
- `gh search repos "user:seandavi pi"` + `"user:seandavi freehand"` (errors recorded); `gh search repos --owner seandavi pi --limit 20`
Web via curl (generic User-Agent `Mozilla/5.0 (research)`):
- `curl https://registry.npmjs.org/@seandavi%2Fpi-freehand`; `curl https://registry.npmjs.org/pi-freehand`
- `curl https://www.npmjs.com/package/@seandavi/pi-freehand` (403); `curl https://www.npmjs.com/package/pi-freehand` (403)
- `curl https://github.com/seandavi/pi-freehand/wiki` (302)
- `curl https://seandavi.github.io/` (200 redirect stub → seandavis.net); `curl https://seandavis.net/` (200); `curl https://seandavis.net/projects/pi-freehand/` (404)
- `curl https://pi.dev/packages/@seandavi/pi-freehand` (200, benchmark grep = 0)
Local text tools: `grep -rn -i benchmark work/F0/`, python3 regex audits of README numbers.
Scratch outputs saved under work/F0/ (README.md, package.json, tree.txt, commits.txt, issues.txt, forks.txt, pr3/pr4, npm-*.txt, search-*.json, blog/seandavis files, src/*.ts copies).
Built-in browser captures read (Mac helper): captures/q01.txt–q11.txt, p05-1.txt–p05-3.txt (all present at final re-check; INDEX.txt absent) (see Captures section; re-checked near end — list above is everything present at that check).
