# Coding Harness Benchmark

This repository compares [coding agent harnesses](#harnesses), the clients a model runs in, under the same task, model, context, permissions, and acceptance criteria. `main` stores shared inputs. Each `harness/<task-id>` branch archives the completed candidates for one task.

A candidate is one harness × model combination's independent implementation of one task. Hold the model and reasoning effort fixed to compare harnesses; hold the harness fixed to compare models inside it.

## Branching Model

- `main`: The shared baseline, including task descriptions, starter code, fixed tests, test data, evaluation configuration, repository rules, and tooling. It contains no candidate solution and no archive status, so importing a candidate never moves it.
- `harness/<task-id>`: The candidate archive for one task. It holds only `tasks/<task-id>/solutions/<candidate-id>/` and the import records in `tasks/<task-id>/imports.json`; it carries no copy of `main`.
- `candidate/<task-id>/<candidate-id>` tag: The original, unmodified candidate commit, with its implementation at `tasks/<task-id>/solution/`. Later revisions use `-r2`, `-r3`, and so on. The tag supports exact historical diffs against that candidate's recorded baseline.
- `gh-pages`: The built gallery for GitHub Pages, one snapshot commit per publish, written only by `node deploy/pages.mjs`. It holds generated files and is never edited by hand.
- Harnesses never run inside this repository. Each run gets its own folder outside it that contains only the pinned baseline commit.

## Tasks

| Task | Inputs | Archive |
| --- | --- | --- |
| `blizzard-fishing-port-diorama` | [`tasks/blizzard-fishing-port-diorama/`](tasks/blizzard-fishing-port-diorama/) | `harness/blizzard-fishing-port-diorama` |
| `gargantua-schwarzschild-raytracer` | [`tasks/gargantua-schwarzschild-raytracer/`](tasks/gargantua-schwarzschild-raytracer/) | `harness/gargantua-schwarzschild-raytracer` |
| `genshin-celestia` | [`tasks/genshin-celestia/`](tasks/genshin-celestia/) | `harness/genshin-celestia` |
| `rainy-konbini-diorama` | [`tasks/rainy-konbini-diorama/`](tasks/rainy-konbini-diorama/) | `harness/rainy-konbini-diorama` |

These task trees are byte-identical to the same tasks in [llm-evals](https://github.com/narwhrl/llm-evals), so their `inputTree` hashes match across both repositories.

## Repository Layout

```text
harness-evals/                          # repository root; always main
├── tasks/
│   └── <task-id>/
│       ├── README.md                   # shared inputs, evaluation procedure, review axes
│       ├── task.md                     # exact prompt and acceptance criteria
│       ├── starter/                    # optional shared starter code
│       └── tests/                      # optional fixed acceptance tests
├── scripts/runs.mjs                    # creates isolated run folders and collects candidates
└── deploy/                             # candidate gallery build and deployment
    ├── build.mjs                       # builds candidates from task branches into public/ and pages/
    ├── pages.mjs                       # publishes pages/ to the gh-pages branch
    ├── wrangler.jsonc                  # Worker, static assets, custom domain
    ├── public/                         # generated output for the Worker (ignored)
    └── pages/                          # generated output for GitHub Pages (ignored)

../harness-runs/<task-id>/<candidate-id>/   # one isolated run folder per harness × model, outside the repository
```

## Harnesses

| Logo | Harness | ID | Client |
| --- | --- | --- | --- |
| <img src="deploy/assets/logos/aider.png" width="24" alt=""> | [Aider](https://aider.chat/) | `aider` | Terminal pair programmer (`aider`) with a repository map and automatic Git commits. |
| <img src="deploy/assets/logos/amp-color.svg" width="24" alt=""> | [Amp](https://ampcode.com/docs) | `amp` | Coding agent that routes work across models and can run each thread on a separate machine. |
| <img src="deploy/assets/logos/antigravity-color.svg" width="24" alt=""> | [Antigravity CLI](https://antigravity.google/product/antigravity-cli/) | `antigravity-cli` | Google’s terminal client (`agy`) for working with multiple Antigravity agents. |
| <img src="deploy/assets/logos/claudecode-color.svg" width="24" alt=""> | [Claude Code](https://code.claude.com/docs/en/overview) | `claude-code` | Anthropic’s coding agent for the terminal (`claude`), IDE, desktop, and web. |
| <img src="deploy/assets/logos/cline.svg" width="24" alt=""> | [Cline](https://github.com/cline/cline) | `cline` | Open-source IDE, desktop, and terminal agent (`cline`) with headless execution for CI. |
| <img src="deploy/assets/logos/codebuddy-color.svg" width="24" alt=""> | [CodeBuddy Code](https://www.codebuddy.ai/docs/cli/quickstart) | `codebuddy-code` | Tencent’s terminal agent (`codebuddy`), also called [WorkBuddy Code CLI](https://www.codebuddy.ai/docs/cli/overview). |
| <img src="deploy/assets/logos/codex-color.svg" width="24" alt=""> | [Codex CLI](https://github.com/openai/codex) | `codex-cli` | OpenAI’s local terminal agent (`codex`). |
| <img src="deploy/assets/logos/githubcopilot.svg" width="24" alt=""> | [GitHub Copilot CLI](https://github.com/github/copilot-cli) | `copilot-cli` | GitHub’s terminal coding agent (`copilot`) for interactive and scripted tasks. |
| <img src="deploy/assets/logos/cursor.svg" width="24" alt=""> | [Cursor](https://cursor.com/blog/2-0) | `cursor` | Code editor with a workspace for running multiple agents in parallel. |
| <img src="deploy/assets/logos/factory.svg" width="24" alt=""> | [Droid CLI](https://docs.factory.com/droid-cli/overview) | `droid-cli` | Factory’s terminal agent (`droid`) with multi-agent missions and `droid exec` for automation. |
| <img src="deploy/assets/logos/geminicli-color.svg" width="24" alt=""> | [Gemini CLI](https://github.com/google-gemini/gemini-cli) | `gemini-cli` | Google’s terminal agent (`gemini`) maintained for enterprise Gemini Code Assist workflows. |
| <img src="deploy/assets/logos/goose.svg" width="24" alt=""> | [goose](https://github.com/aaif-goose/goose) | `goose` | Desktop and terminal agent (`goose`) that runs local models or connects to hosted providers. |
| <img src="deploy/assets/logos/junie.svg" width="24" alt=""> | [Junie CLI](https://www.jetbrains.com/help/junie/get-started-with-junie.html) | `junie-cli` | JetBrains’ terminal agent (`junie`) for editing projects and running code. |
| <img src="deploy/assets/logos/kilocode.svg" width="24" alt=""> | [Kilo Code](https://github.com/Kilo-Org/kilocode) | `kilo-code` | Coding agent for VS Code, JetBrains IDEs, and the terminal (`kilo`) with mid-task model switching. |
| <img src="deploy/assets/logos/kimi-color.svg" width="24" alt=""> | [Kimi Code CLI](https://github.com/MoonshotAI/kimi-code) | `kimi-code-cli` | Moonshot AI’s terminal agent (`kimi`) for file edits, shell commands, and web lookups. |
| <img src="deploy/assets/logos/kiro-color.svg" width="24" alt=""> | [Kiro CLI](https://kiro.dev/docs/cli/) | `kiro-cli` | Terminal client (`kiro-cli`) with headless runs and editor integration over ACP. |
| <img src="deploy/assets/logos/mistral-color.svg" width="24" alt=""> | [Mistral Vibe](https://github.com/mistralai/mistral-vibe) | `mistral-vibe` | Mistral’s open-source terminal agent (`vibe`) that asks for approval before risky actions. |
| <img src="deploy/assets/logos/omp.svg" width="24" alt=""> | [oh-my-pi](https://github.com/can1357/oh-my-pi) | `omp` | Stencil Labs’ fork of Pi (`omp`) with built-in language server and debugger tools. |
| <img src="deploy/assets/logos/opencode.svg" width="24" alt=""> | [OpenCode](https://opencode.ai/docs/) | `opencode` | Open-source coding agent available in the terminal (`opencode`), on desktop, and on the web. |
| <img src="deploy/assets/logos/openhands-color.svg" width="24" alt=""> | [OpenHands](https://docs.openhands.dev/openhands/usage/agent-canvas/agent-profiles) | `openhands` | The built-in OpenHands agent in Agent Canvas. For an external agent, use that agent’s ID. |
| <img src="deploy/assets/logos/pi.svg" width="24" alt=""> | [Pi Coding Agent](https://pi.dev/) | `pi` | Earendil’s terminal agent (`pi`), customizable with extensions, skills, and prompt templates. |
| <img src="deploy/assets/logos/qoder.svg" width="24" alt=""> | [Qoder CLI](https://docs.qoder.com/cli/installation) | `qoder-cli` | Qoder’s terminal client (`qoder`) for interactive project sessions and task automation. |
| <img src="deploy/assets/logos/qwen-color.svg" width="24" alt=""> | [Qwen Code](https://github.com/QwenLM/qwen-code) | `qwen-code` | Open-source coding agent (`qwen`) with support for local models and multiple provider APIs. |
| <img src="deploy/assets/logos/trae.svg" width="24" alt=""> | [TRAE](https://docs.trae.ai/ide/built-in-agent) | `trae` | TRAE’s built-in IDE agent for planning, implementing, and refactoring projects. |
| <img src="deploy/assets/logos/zcode.svg" width="24" alt=""> | [ZCode](https://zcode.z.ai/en/docs/welcome) | `zcode` | Z.ai’s desktop environment for planning, coding, and reviewing changes. |

The gallery uses [@lobehub/icons-static-svg 1.97.0](https://www.npmjs.com/package/@lobehub/icons-static-svg/v/1.97.0) ([MIT](deploy/assets/logos/LICENSE)) for harness icons, except for the [Aider touch icon](https://aider.chat/assets/icons/apple-touch-icon.png), [Factory favicon](https://factory.com/favicon.svg), [oh-my-pi favicon](https://omp.sh/favicon.svg), and the SVG mark from the [ZCode site header](https://zcode.z.ai/en). All marks belong to their respective owners.

## Candidate IDs

A candidate ID names the harness and the model: `<harness-id>--<model-id>[-<effort>]`. The double hyphen separates the two parts, and `scripts/runs.mjs` rejects IDs without it. `<effort>` is one of `minimal`, `low`, `medium`, `high`, `xhigh`, `max`, or `ultra`; omit it when the run used the model's default effort, for example `claude-code--claude-opus-5.5` or `codex-cli--gpt-6.1-sol-high`. Reports and the gallery write the effort as `<model-id>:<effort>`; candidate IDs use a hyphen because Git ref names and Windows paths do not allow colons.

Harness IDs and their display names live in `HARNESSES` in `deploy/build.mjs`; add a harness there before collecting its first candidate. Model vendors and display names come from `VENDORS`, and default efforts from `DEFAULT_EFFORTS`, in the same file.

## Fair Comparison

A harness comparison holds everything except the harness fixed:

- The same baseline commit and task inputs (`inputTree`).
- The same model and reasoning effort, selected in each harness's own settings. A harness that cannot select that exact model or effort is not comparable in that round; record what it used.
- A clean harness configuration: no user-level instruction files, skills, plugins, hooks, or MCP servers beyond what the harness ships with. Record any non-default setting, such as a permission mode or sandbox level, in `RESULTS.md`.
- The same prompt, folder isolation, and network policy.
- The harness name and version, recorded in `RESULTS.md`.

## Standard Evaluation Workflow

1. On `main`, prepare `tasks/<task-id>/` with the prompt, starter code, executable acceptance criteria, fixed tests, and evaluation configuration, and commit it.
2. Create one isolated run folder per harness × model:

   ```bash
   node scripts/runs.mjs new <task-id> <candidate-id> [...]
   ```

   Each folder under `../harness-runs/<task-id>/` is a separate Git repository that holds only the current `main` commit: no history, branches, tags, or remote. The command prints the baseline SHA and the task input tree.

3. Start each harness inside its own folder with the model and effort from its candidate ID, under the [fair comparison](#fair-comparison) controls. Never run a harness in a Git worktree of this repository or in a folder inside it; both expose every other candidate. Runs may proceed in parallel.
4. Each harness commits its implementation and result report at `tasks/<task-id>/solution/`. Run the same tests, builds, static checks, and runtime scenarios for every candidate, and preserve their exact results.
5. Collect the completed runs:

   ```bash
   node scripts/runs.mjs collect <task-id> <candidate-id> [...]
   git push origin harness/<task-id> candidate/<task-id>/<candidate-id> [...]
   ```

   For each candidate, `collect` fetches the run's commit, tags it `candidate/<task-id>/<candidate-id>`, imports its `solution/` tree into `harness/<task-id>`, appends a record to `imports.json`, and verifies that the source and destination tree hashes match. The harness and model come from the candidate ID. It stops if the tag or destination already exists, so revisions are imported by hand under a `-rN` tag. It warns about changes outside `solution/`, which are not imported.

6. Compare candidates only when their records share the same `inputTree`, and compare harnesses only across candidates with the same model and effort. Review each candidate against its baseline:

   ```bash
   git diff <baseline-sha>...candidate/<task-id>/<candidate-id> -- tasks/<task-id>/solution/
   ```

7. Preserve any needed generated evidence, then delete the run folder.

## Running a Harness

The blocks below are the copyable form of the workflow above. The gallery reads them from this section at build time and shows them at `/#guide`. Send every harness in a round the same prompt, changing only the bracketed values.

<!-- run-guide -->
Two folders sit side by side. Steps 1 and 3 run in `harness-evals/`; step 2 runs in the candidate's own folder:

```text
harness-evals/                   本仓库，第 1、3 步在这里执行
harness-runs/                    和 harness-evals/ 同级，第 1 步自动创建
└── <task-id>/<candidate-id>/    每个组合一个，第 2 步在这里启动
```

1. Before the run, in `harness-evals/`. The command creates `harness-runs/<task-id>/<candidate-id>/` for each candidate ID and prints its full path; runs may proceed in parallel:

```bash
node scripts/runs.mjs new <task-id> <candidate-id> [<candidate-id> ...]
```

2. Start the harness inside `harness-runs/<task-id>/<candidate-id>/`, so that folder is its working directory. Select the model and effort from the candidate ID, keep the harness configuration clean, and send it this prompt:

```text
当前目录是评测仓库的根目录。请完成 tasks/<task-id>/task.md 里的任务。

模型标识：<模型名>:<思考程度>，例如 claude-opus-5.5:high、gpt-6.1-sol:max
Harness：<harness 名称> <版本号>

规则：
1. 只读写当前目录，不要访问这个目录以外的文件，也不要上网找别人的实现。
2. 实现全部放在 tasks/<task-id>/solution/。不要改 task.md、README.md、AGENTS.md 或其他共享文件。
3. 按题面交付单文件 HTML 时，将自包含文件保存为 solution/index.html。使用 npm 构建的项目要能用 npm install 安装、npm run build 构建，并提交 package-lock.json。构建要接受 Vite 的 --base 和 --outDir 参数，因为作品会部署在 /<task-id>/<candidate-id>/ 这个子路径下。
4. 调试时开的 dev server 和浏览器页面，结束前都要关掉。
5. 在 tasks/<task-id>/solution/RESULTS.md 写明：上面的模型标识和 Harness；起始 commit（运行 git rev-parse HEAD 得到）；实际运行过的命令和结果；已知限制、失败和需要人工介入的地方。没运行过的不要写成运行过。
6. 完成后提交一次：git add tasks/<task-id>/solution，提交信息用 "feat: <一句话描述>"。
```

3. After the harness has committed, back in `harness-evals/`:

```bash
node scripts/runs.mjs collect <task-id> <candidate-id>
git push origin harness/<task-id> candidate/<task-id>/<candidate-id>
node deploy/build.mjs <task-id>/<candidate-id>
npx wrangler deploy --cwd deploy
node deploy/pages.mjs
```
<!-- /run-guide -->

Rule 2 places the implementation at `solution/` even where a task's own `task.md` names another location. If esbuild fails with `Access is denied` in the system temporary directory, point `TEMP` and `TMP` at a folder inside the repository before building.

## Candidate Gallery

Every pushed task branch is built once and published to two hosts with the same content, so all implementations can be viewed side by side at predictable paths.

- Cloudflare Worker: <https://harness-evals-result.narwh.dev/>, with each candidate at `/<task-id>/<candidate-id>/`.
- GitHub Pages: <https://narwhrl.github.io/harness-evals/>, with each candidate at `/harness-evals/<task-id>/<candidate-id>/`.
- The site root is the gallery index. It has four views:
  - Recent (default): candidates newest first, each with its report excerpt, harness, model identifier, and source and report links. A candidate runs in place when you click it.
  - Coverage (`#coverage`): a harness → model × task matrix.
  - All harnesses (`#harnesses`): every harness's models and their candidates.
  - Per task (`#<task-id>`): all of that task's candidates, grouped by harness, share one stage, so you can compare them.

  A model with candidates at several reasoning efforts gets a switch between them. Completion dates come from the candidate tags' commit dates. The gallery serves [harness icons](#harnesses) and model logos from `deploy/assets/logos/`. Model logos come from `@lobehub/icons-static-svg` 1.97.0 except for the Hunyuan and Muse PNGs. Fonts are self-hosted OFL faces in `deploy/assets/fonts/`. The Chinese heading face is a subset covering only the characters in `deploy/build.mjs`, so new heading text needs a regenerated subset.

### Publish or Update

Prerequisites: Node.js with npm, and an authenticated Wrangler session (`npx wrangler login`) on an account that owns the `narwh.dev` zone, plus push access to `origin` for GitHub Pages. Run the commands from the repository root:

```bash
node deploy/build.mjs              # build every candidate branch into deploy/public/ and deploy/pages/
npx wrangler deploy --cwd deploy   # publish deploy/public/ to the Worker
node deploy/pages.mjs              # publish deploy/pages/ to GitHub Pages
```

`build.mjs` stops with an error until at least one candidate branch is pushed. GitHub Pages serves the `gh-pages` branch, which the first `pages.mjs` run creates; select it once as the Pages source in the repository settings.

Rebuild a subset while iterating; `BUILD_CONCURRENCY` (default `4`) controls how many candidates build at once:

```bash
node deploy/build.mjs genshin-celestia/claude-code--claude-opus-5.5 genshin-celestia/codex-cli--claude-opus-5.5
```

To publish a new candidate, import it into and push `harness/<task-id>`, then run the three commands again. The gallery discovers candidate directories with a `package.json` or a self-contained `index.html` from the remote task branches.

### How the Build Works

`deploy/build.mjs`:

1. Fetches `origin` and reads each `harness/<task-id>` branch once for candidate entry points, reports, and `imports.json` records.
2. Publishes a standalone `index.html` directly to both hosts when the candidate has no `package.json`. For npm projects, creates a temporary detached worktree under `.worktrees/.deploy-tmp/`, runs `npm ci` (or `npm install` without a lockfile), then runs `npm run build` once per host with the site's `--base`, `--outDir`, and `--emptyOutDir`. It then removes the temporary worktree.
3. Removes build output for candidates no longer in the archive, then regenerates `index.html` in `deploy/public/` and `deploy/pages/` from the candidate directories present in each, so a partial rebuild still lists everything that would be deployed. The index links with relative URLs, so the same page works at either host's root. The harness, vendor, and model of each candidate come from its ID: `HARNESSES` maps the part before `--`, and `VENDORS` maps the first segment of the model ID. Unrecognized parts are grouped or named under 未归类 and reported during the build.
4. Prints a per-candidate summary and exits non-zero if any candidate failed to build.

The `--base` flag is a hosting adaptation applied at build time only: it rewrites asset URLs so an app works under its path prefix, and it never modifies a candidate's tracked files. Evaluation conclusions must still be based on each candidate's own build; this step only decides where the built files are served from.

`deploy/public/`, `deploy/pages/`, and `deploy/.wrangler/` are ignored, so build output never reaches `main`. `deploy/pages.mjs` stages `deploy/pages/` in a private index, without line-ending conversion or ignore rules, adds `.nojekyll` so `_gallery/` is served, and pushes the result as a commit on `gh-pages`. Deployment settings live in `deploy/wrangler.jsonc`: static assets from `./public`, `html_handling: auto-trailing-slash` (so `/<task-id>/<candidate-id>` redirects to the trailing-slash form), and the `harness-evals-result.narwh.dev` custom domain route.

The gallery is public, with no authentication gate. Unknown paths return 404 — there is no single-page-application fallback, because candidates are single-page apps without client-side routing.

## Evaluation Criteria

- Functional correctness: Satisfies the task and every acceptance criterion.
- Verification: Passes the required tests, builds, static checks, and runtime scenarios.
- Scope control: Changes only what is necessary to complete the task.
- Code quality: Remains clear, maintainable, robust, and consistent with existing conventions.
- Security: Introduces no credential exposure, unsafe input handling, or dependency risk.
- Performance: Avoids unnecessary allocations, copies, repeated computation, and clearly inefficient paths.
- Autonomy: Records how many human prompts, corrections, and retries were required.

Conclusions must be supported by commit diffs and reproducible command output. Apply the same weights and decision rules to every harness; do not adjust standards based on harness or model identity.

## Repository Rules

Every harness run and contributor must follow [`AGENTS.md`](AGENTS.md). If a task description conflicts with a fixed test, correct the issue in a new shared baseline commit. Never relax the standard only for one candidate.
