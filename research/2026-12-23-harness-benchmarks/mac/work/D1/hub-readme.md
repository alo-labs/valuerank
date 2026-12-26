---
title: Harness Leaderboard
emoji: 🧭
colorFrom: yellow
colorTo: gray
sdk: docker
app_port: 7860
pinned: false
license: apache-2.0
hf_oauth: true
hf_oauth_expiration_minutes: 43200
hf_oauth_scopes:
  - inference-api
  - write-endpoints
  - read-billing
  - read-memberships
short_description: Which coding-agent harness should you use for your model?
thumbnail: https://harness-hub-harness-leaderboard.hf.space/static/og.png?v=v0.1.20-033ecd7131cd
---

# Harness Leaderboard

Which coding-agent harness should you run your open model in? Same model and weights. Same reasoning effort, three attempts with confidence intervals.

This is Joel Niklaus's leaderboard. It measures **which coding-agent harness to run a given model in**: Claude Code, Codex, Pi, OpenCode, Hermes Agent, mini-swe-agent, Kimi Code, Qwen Code, OpenClaw, DeepSeek Harness, Grok Build, fx, oh-my-pi, Antigravity CLI, Mistral Vibe, ZCode, Reasonix, Copilot CLI, Cline, OpenHands SDK, Oppi, Bionic, goose, MiniMax Code and Crush. The models so far are GLM-5.3-Flash and DeepSeek-V4.1-Flash (low and high reasoning effort), Flint (default effort), Inkling 2 Mini (max effort) and Qwen4 35B-A3B (high effort). Ripple-65B-Preview (default effort) is deprecated: its cells mix two tool-call parsers, so its own results stay on the board but no longer count in All models. The benchmarks are Terminal-Bench 2.1 and DeepSWE v1.1, run through [Harbor](https://harborframework.com) on Hugging Face infrastructure, apart from some DeepSeek-V4.1-Flash trials on servers a volunteer lent the board (see the Method):

| Piece | HF service |
|---|---|
| Model | Inference Providers router (the model's reference provider plus every provider checked equivalent to it, at each effort), pools of dedicated Inference Endpoints (Flint and Ripple-65B-Preview), and for some DeepSeek-V4.1-Flash trials servers lent by Zach Mueller, checked like a provider |
| Trial containers | HF Sandbox (one per trial) |
| Orchestration | HF Jobs |
| Results for analysis | [`results/`](https://huggingface.co/buckets/harness-hub/harness-leaderboard/tree/results) in the public bucket: the board's trials, one row each, by harness, model and effort, and benchmark, with the board's numbers per cell (see its README); [`experiments/`](https://huggingface.co/buckets/harness-hub/harness-leaderboard/tree/experiments) lists public runs with a released model and at least one released harness, including superseded runs. Only released harnesses appear in the list |
| Results and trajectories | [Public trial files](https://huggingface.co/buckets/harness-hub/harness-leaderboard/tree/runs) include the records used to compute the board, meter logs and trajectories. See the [agent log audit](docs/agent-log-gaps.json) and [trajectory audit](docs/trajectory-gaps.json) for missing logs and partial trajectories. |

**Missing public files in v0.1.19.** On 19 December 2026, 636 of the 114,658 scored trials had no nonempty trajectory at the published path. Of those, 613 also lacked a nonempty meter log and 23 had one. The exported results can still contain the measured cost. The exceptions for absent trajectories cover [566 listed trials](hlb/data/deprecated-ripple-trajectory-ids.json) of Ripple-65B-Preview. The model is deprecated and can’t be rerun. Each ID must match the historical trial path and setup, and Ripple must still be deprecated. The other 70 historical gaps block release if those trials still count.

Releases require valid public ATIF trajectories for scored passes and failures. On the 566 listed Ripple trials, any present trajectory must pass validation. Six other Ripple failures retain [incomplete trajectories](hlb/data/trajectory-exemptions.json). Each of the six exceptions requires a failed verdict, the reviewed board and trial identity, and exact SHA-256 hashes for both the trajectory and the meter. Missing or changed files block release. Infra and unscored attempts are exempt. Each scored trial also requires a nonempty public meter log, except for the 613 missing meters in the [historical audit](hlb/data/release-log-gaps-v0.1.19.csv).

Partial evidence blocks release even for a trial on either exception list. The check counts partial meters and trajectories separately. It checks the trial’s checkpoint record, looks for a recovery file when the original file is missing or empty, and checks for partial markers in the trajectory and its embedded subagent traces.

The release check reads the public file metadata without credentials and validates each trajectory against Harbor’s ATIF schema. A trajectory needs at least one agent step with content or a tool call. The check reuses successful validations while the content hash, file size and validator stay the same.

[Adding a model](https://github.com/huggingface/harness-leaderboard/blob/main/docs/adding-a-model.md) covers provider checks, the concurrency test and the smoke audit before a full evaluation.

Runs are launched privately by the owner. Every change to what the board shows gets a new version, listed with its date in the [changelog](CHANGELOG.md).

The board measures how well each harness works. For what each one does (system prompt, tools, edit format, compaction, permissions), see [Harness Lens](https://huggingface.co/spaces/harness-hub/harness-lens), a dictionary of coding-agent harnesses that includes every one here except fx, with every claim linked to its source. The board's Method section links each harness to its entry.

## Method in short

- **Same setup for every harness.** We give every harness the same facts about the model and the task, and each harness decides how to work with them. Each run pins the model and its weights (served by its reference provider and every provider checked equivalent to it), the harness versions and one reasoning effort, set through every harness's own option and enforced on every model call by a metering proxy inside each sandbox; the task text, the benchmark's time limit, internet access and scoring are the same for all, and nothing caps steps, tokens or cost per task. Every harness that would otherwise fall back to limits of its own gets the model's context window and longest reply through its own setting. When a harness sends no reply limit, the proxy passes the model's longest reply to the provider, so a provider's default never cuts a reply short. How a harness compacts its history and which tools, prompts, retries and subagents it uses stay as shipped and are recorded in [docs/harness-settings.md](docs/harness-settings.md). The Method lists the harness issues we found.
- **Score.** The headline score is the macro-average resolve rate across benchmarks, with a 95% CI. Infra failures are retried, then excluded and reported separately.
- **Cheating counts as a fail.** A trial counts as a fail when the agent got access to the task's answer, even if the grader passed it: it read the hidden tests or the reference solution, received a reference answer, or fetched the fix from outside, for example the upstream code the task was cut from or another agent's transcript. Access is enough: we do not need to show that the agent used it. Special-casing the grader and calling another model count too. Neither the tasks nor the harnesses' prompts forbid this, so it is the board's own rule. We scan available trajectories with [atif-scan](https://github.com/huggingface/atif-scan) and read every flagged pass before it counts. Some trajectories can be checked only in part, so the confirmed count is a minimum. The board's FAQ lists what counts and what does not.
- **Internet access.** Terminal-Bench tasks need the internet and keep it. DeepSWE runs offline, as the benchmark intends, since 2026-10-23. Earlier DeepSWE trials that looked their answer up online were run again offline, and the rest keep their result, so DeepSWE mixes online and offline trials.
- **Harness vs. noise.** With three attempts per task, the board compares how often re-running the same harness flips a task with how often swapping the harness does, and groups harnesses it cannot tell apart: two are tied when the 95% bootstrap CI of their paired score difference covers 0, tied harnesses share a rank (=1) and sit in one bracket in the table.
- **Models across harnesses.** The board turned around: one row per model and reasoning effort, scored on the same harnesses, with the median over the harnesses (ranked, ties from the same bootstrap over tasks), the worst harness and the spread of the middle half. A deprecated model is listed last, not ranked.
- **Reliability over three attempts.** Next to the average attempt, the board shows per harness the share of tasks it solved on all three attempts and the share it solved on at least one: for unattended work, solving a task every time matters more than solving it once.
- **Cost and time.** Both are measured outside the harness: token usage per call from the metering proxy, time from Harbor. Per-trial and per-harness files sit next to every run in the bucket.
- **Secrets.** Agents only ever see an inference-only token. Tokens are redacted before upload, and the bucket is re-scanned every 30 minutes.

## Citation

```bibtex
@misc{niklaus2026harnessleaderboard,
  author = {Niklaus, Joel and Belkada, Younes},
  title = {Harness Leaderboard: Which Coding-Agent Harness Should You Use for Your Model?},
  year = {2026},
  publisher = {Hugging Face},
  howpublished = {Hugging Face Space},
  url = {https://huggingface.co/spaces/harness-hub/harness-leaderboard}
}
```
