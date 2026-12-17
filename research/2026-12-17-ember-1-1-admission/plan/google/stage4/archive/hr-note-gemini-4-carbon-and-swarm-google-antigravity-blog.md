---
title: Gemini 4 Carbon and /swarm | Google Antigravity Blog
id: gemini-4-carbon-and-swarm-google-antigravity-blog
tags:
- e3-google-s4
- e3-google-test
- google-plan-allowances-575231
created: '2026-12-17T06:59:00.049193Z'
source: https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity
source_domain: antigravity.google
fetched_at: '2026-12-17T06:58:59.863659Z'
fetch_provider: crawl4ai
status: draft
type: note
deprecated: false
summary: Gemini 4 Carbon and /swarm - BlogblogBlogBlogGemini 4 Carbon and /swarm -
  Blog
---

0:00 / 0:00
Gemini 4 Carbon and /swarm - BlogblogBlogBlogGemini 4 Carbon and /swarm - Blog
# Gemini 4 Carbon and /swarm
·Nov 10, 2026·2 min read
Share
Copy link[Share on X](https://x.com/intent/tweet?text=Gemini%204%20Carbon%20and%20%2Fswarm&url=https%3A%2F%2Fantigravity.google%2Fblog%2Fgemini-4-carbon-in-google-antigravity%2F)[Share on Bluesky](https://bsky.app/intent/compose?text=Gemini%204%20Carbon%20and%20%2Fswarm%20https%3A%2F%2Fantigravity.google%2Fblog%2Fgemini-4-carbon-in-google-antigravity%2F)[Share on LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fantigravity.google%2Fblog%2Fgemini-4-carbon-in-google-antigravity%2F)Share
Today, we’re rolling out [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) inside Google Antigravity alongside [`/swarm`](https://antigravity.google/docs/swarm) (in preview), pairing our strongest model for long-horizon software engineering, knowledge work, scientific discovery, and cybersecurity with native multi-agent team orchestration.
## Put Gemini 4 Carbon to work with `/swarm`
Working with a single agent works well for scoped tasks, but breaks down when a change spans dozens of files and test suites. Dynamic subagents evolved that into a primary agent spinning off isolated helper agents: powerful for delegating one-off tasks, but still bottlenecked by a single coordinator context reviewing, synthesizing, and routing every step. With `/swarm`, working with Antigravity turns into orchestrating a coordinated system of specialized agents that plan, build, and verify in parallel.
Instead of brittle hierarchical chains where context degrades, `/swarm` passes your prompt to a family of agents: a coordinator that spins up specialized parallel workers in isolated git worktrees so edits never collide, and adversarial verifiers dedicated to running tests and challenging diffs. Every agent collaborates directly on a shared, append-only message board, parking at zero token cost when idle and activating the instant an agent needs input.
Typing /swarm in the composer as the coordinator spins up parallel workers and a verifier that post to the shared message board.
To keep multi-agent execution transparent rather than an opaque black box, `/swarm` ships with a built-in Swarm UI in Antigravity’s side pane (and a live full-screen terminal board via [`/swarm board`](https://antigravity.google/docs/swarm#live-board) or `Alt`+`S` in the CLI):
  * **Live Board, Roster, and Graph replay:** Watch your agent team debate trade-offs in real time on the Board feed, inspect live tool activity or jump into any agent’s trajectory from the Members roster to steer it, and scrub through the interactive Graph timeline to see how the team converged from initial brief to verified code.


Clicking through the Board feed, Members roster, and interactive Graph timeline in the Swarm side pane.
  * **Right-sized multi-model teams with Gemini 4 Carbon:** Because agents in a swarm can be pinned to different models, you can match model intelligence to each role. While Gemini 4 Argon remains an ideal choice for most advanced engineering and knowledge work tasks, Carbon is built to explore thoroughly, reason deeply, and run extended verification loops using more tokens (ranking #1 on [CursorBench 4.0](https://cursor.com/cursorbench) and [Perplexity’s WANDR](https://www.perplexity.ai/hub/blog/wandr-benchmark-evaluating-research-agents-that-must-search-wide-and-deep)). That makes Carbon ideal for high-leverage coordinator, architecture, cybersecurity auditing, and adversarial verification roles while lighter, faster models handle the parallel file edits and routine implementation tasks.


Pinning an agent to Gemini 4 Carbon from the Members roster, alongside workers running on Gemini 4 Argon.
Inside Google, in five weeks of internal dogfooding of `/swarm`, Google engineers ran swarms to tackle gnarly multi-package migrations, cross-subsystem root-cause investigations, and complex architectural redesigns. (As a fair warning, even with zero-token idle waits and dynamic model hot-swapping, parallel multi-agent systems consume quota much faster than a standard chat.)
## Getting started
When your ambition outgrows a single conversation, `/swarm` with Gemini 4 Carbon puts an entire multi-agent team behind your keyboard. Starting today, [Google AI Ultra subscribers](https://one.google.com/about/google-ai-plans/) can build with Gemini 4 Carbon in the Antigravity App, the Antigravity CLI, and [Antigravity IDE extensions](https://antigravity.google/docs/ide/extensions), and `/swarm` is rolling out today in preview across the Antigravity App and CLI. Enterprises can access Gemini 4 Carbon in [Gemini for business](https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-overview), and scientists and researchers can [apply](https://forms.gle/WvmBbPvRbpKG1BPn9) for a chance to get access to both Argon and Carbon via Antigravity’s highest usage tier free of charge for 6 months.
[Download Antigravity](https://antigravity.google/download)
Share
Copy link[Share on X](https://x.com/intent/tweet?text=Gemini%204%20Carbon%20and%20%2Fswarm&url=https%3A%2F%2Fantigravity.google%2Fblog%2Fgemini-4-carbon-in-google-antigravity%2F)[Share on Bluesky](https://bsky.app/intent/compose?text=Gemini%204%20Carbon%20and%20%2Fswarm%20https%3A%2F%2Fantigravity.google%2Fblog%2Fgemini-4-carbon-in-google-antigravity%2F)[Share on LinkedIn](https://www.linkedin.com/sharing/share-offsite/?url=https%3A%2F%2Fantigravity.google%2Fblog%2Fgemini-4-carbon-in-google-antigravity%2F)Share
## More in Model
[View all](https://antigravity.google/blog/?category=model)
[ ModelNano Banana 3 in Google Antigravity Dec 8, 2026·1 min read ](https://antigravity.google/blog/nano-banana-3/)[ ModelGemini 4 Neon in Google Antigravity Nov 18, 2026·2 min read ](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/)[ ModelGemini 4 Hydrogen and Orchestrator Nov 12, 2026·3 min read ](https://antigravity.google/blog/gemini-4-hydrogen-in-google-antigravity/)
