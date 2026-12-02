---
title: '[Bug]: agy CLI: when the background safety pre-check hits HTTP 429, every
  tool call is re-reviewed by a larger model and silently drains the plan''s 5-hour
  and weekly quota (about 2.6x normal burn rate) · Issue #1886 · google-antigravity/antigravity-cli'
id: bug-agy-cli-when-the-background-safety-pre-check-hits-http-429-every-tool-call-i
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:14:33.922134Z'
updated: '2026-12-02T16:36:00.696129Z'
source: https://github.com/google-antigravity/antigravity-cli/issues/1886
source_domain: github.com
fetched_at: '2026-12-02T15:14:33.702801Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: Suggested by bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151
  — linked quota-burn iss...
---

*Suggested by [[bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151]] — linked quota-burn issue with measured per-model drain*

[Skip to content](https://github.com/google-antigravity/antigravity-cli/issues/1886#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/1886) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/1886) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/1886) to refresh your session. Dismiss alert
#  [Bug]: agy CLI: when the background safety pre-check hits HTTP 429, every tool call is re-reviewed by a larger model and silently drains the plan's 5-hour and weekly quota (about 2.6x normal burn rate)
Copy link
Copy link
Backlog
Backlog
[[Bug]: agy CLI: when the background safety pre-check hits HTTP 429, every tool call is re-reviewed by a larger model and silently drains the plan's 5-hour and weekly quota (about 2.6x normal burn rate)](https://github.com/google-antigravity/antigravity-cli/issues/1886#top)#1886
Copy link
Labels
[](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%221.5.17%22)Something isn't working[comp:agent capabilities](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Aagent%20capabilities%22)Background Tasks & Subagents, Permissions, Sandbox[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks[subtype:macOS](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3AmacOS%22)macOS specific issues (e.g., /var symlink handling)
## Description
opened [on Nov 26, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1886#issue-6619305528)
Issue body actions
### Antigravity CLI Version
1.5.17 (the long-running session in the same workspace was on 1.5.14)
### Environment Context
  * **OS:** macOS
  * **Shell:** not relevant to this report
  * **Terminal Emulator:** not relevant to this report
  * **Runtime Version:** agy 1.5.17
  * **Hardware Details:** one machine, many concurrent agy sessions; CLI started with `--dangerously-skip-permissions`, global tool permission set to always proceed
  * Switching `--mode` (default, accept-edits, auto) or omitting the flag did not change the number of monitor calls in a controlled test (3 runs per setting, identical counts).
  * A control run with read-only single commands instead of chained shell commands cut pre-check triggers from 2 to 0 in the same task, so a workaround exists, but it does not address the escalation behavior below.


### Steps to Reproduce
**Summary**
In agy 1.5.17, the background safety monitors that run before tool calls write their activity to the CLI log. When the lightweight pre-check monitor (`sir_flash_lite`) exhausted its own quota and started returning HTTP 429, the heavier review monitor (`severe_internal_risks_agy`) was invoked on almost every tool call instead of only on flagged ones. Those review calls appear to be billed against the user's main plan quota, and they are not recorded in the local conversation database. The user-visible effect was that the 5-hour and weekly quota percentages dropped about 2.6 times faster per unit of normal work, with no change in the work being done.
**Steps (as observed, one machine, many concurrent sessions)**
  1. Run many agy sessions in parallel on one machine, doing ordinary tool-heavy work: shell commands, file edits, MCP calls. Commands that chain with `&&`, pipes or `2>/dev/null` and non-read-only tools make the pre-check fire often.
  2. Keep this up for a few hours. In our log for one day, `sir_flash_lite` ran about 4,800 times in 3.5 hours (about 5,600 in a rolling 5 hours).
  3. At 18:46:37 local time the pre-check began failing with: `RESOURCE_EXHAUSTED (code 429): You have exhausted your capacity on this model. Your quota will reset after 1h29m57s`.
  4. From then until the pre-check quota reset (about 1.5 hours), every tool call that reached the monitors was followed by a `severe_internal_risks_agy` call. In the log, 994 pre-check 429 errors line up almost one to one with 915 review calls.
  5. At 20:02 the review monitor itself returned `HTTP 429: Individual quota reached ... Resets in 37m22s`. The reset time matched the main 5-hour window reset reported by `/usage`, and also matched the 429 countdown of the main chat model, which suggests the review calls draw from the same pool as normal chat.


### Expected Behavior
  * A failure of the lightweight pre-check should not turn into a heavier review of nearly every tool call. Either skip the review when the pre-check errors, or fail open with a visible warning.
  * Monitor calls should not consume the user's plan quota, or at least their cost should be visible in `/usage` and in the conversation record.


**Suggested fix**
  1. Do not escalate to the review monitor when the pre-check fails with an error. Treat the failure separately from a real risk signal.
  2. Give the monitors their own quota, or exclude their calls from the user's plan quota.
  3. If monitor calls must count, show them in `/usage` and in the conversation record, and surface a warning when the pre-check is rate-limited.


### Actual Behavior / Error Screenshots
  * Review calls ran on almost every tool call during the pre-check outage, each sending a long trajectory (about 280K characters on average in our logs).
  * During the outage window (18:49 to 20:00), `/usage` fell 36 points in 5-hour quota and 9 points in weekly quota. Counting only the tokens recorded in the conversation database, that is about 2.6 times the normal rate per token (1.007% per million weighted tokens, against 0.381% before). After adding the character volume of the review calls to the estimate, the rate is flat across the day (about 0.365% per million), so the review calls account for the difference.
  * The review calls do not appear in the conversation database, so token-based accounting cannot explain the drop. It looks like a sudden unexplained rise in cost.
  * After the pre-check quota reset at 20:16 and the main window reset at 20:39, the burn rate returned to normal on its own.


**Impact**
  * About 24 to 25 points of the 5-hour quota and about 6 points of the weekly quota were consumed by monitor calls in one incident, with no visible signal to the user.
  * The more parallel sessions a user runs, the faster the pre-check quota is exhausted, so heavier users are more likely to hit this.
  * There is currently no way to see or budget this cost from the CLI.


### Logs & Configurations
Redacted CLI log excerpts for the 18:46 to 20:04 window and the per-10-minute quota table are available on request. No account identifiers are included in this report.
Related: [#1660](https://github.com/google-antigravity/antigravity-cli/issues/1660) (monitor draws from the user's individual quota bucket), [#1823](https://github.com/google-antigravity/antigravity-cli/issues/1823) (volume of monitor calls), [#1759](https://github.com/google-antigravity/antigravity-cli/issues/1759) (review monitor runs when the pre-check fails).
👍React with 👍58Reacted by 薛定谔, XT-nya, recomvery566j, Atiq Rahman, Chris Yao Qingning, ihiuhi65985, rickphobia, Xian Zhang, taaa, Jiahao Lu and 48 more
## Activity
  1. [manirajc](https://github.com/manirajc)
added 
Something isn't working
[subtype:macOS](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3AmacOS%22)macOS specific issues (e.g., /var symlink handling)
[comp:agent capabilities](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Aagent%20capabilities%22)Background Tasks & Subagents, Permissions, Sandbox
[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks
[on Nov 26, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1886#event-37335992857)
  2. ### JosssphZhou commented on Nov 26, 2026 
Author
More actions
More data from our own logs, in case it helps whoever picks this up. Counts only, taken from `~/.gemini/antigravity-cli/log/cli-*.log` on agy 1.5.17 and 1.5.18, with many CLI sessions running in parallel on one account.
**The 429 window looks fixed, not rolling.** Both `sir_flash_lite` 429 episodes we saw reset exactly 5 hours apart, at the same minute and second (20:16:34 and 01:16:34 local). Counting pre-checks per fixed 5-hour window:  
| Window (local)  | Successful pre-checks  | 429s  | Pre-checks before the first 429  |  
| --- | --- | --- | --- |  
| Nov 25 15:16 to 20:16  | 4441  | 897  | 4435  |  
| Nov 25 20:16 to 01:16  | 4633  | 841  | 4537  |  
| Nov 26 01:16 to 06:16  | 2281  | 0  | n/a  |  
| Nov 26 06:16 to 11:16  | 2219  | 0  | n/a  |  
Both times the 429s started at roughly 4400 to 4550 pre-checks in the window. Two samples only, and we could not tell whether the limit counts requests or input size.
**The fallback is where the quota goes.** During the Nov 26 00:31 to 01:16 episode there were 1111 large-model reviews that day, and 857 of them logged `parent sir_flash_lite failed, running it anyway`. A review averaged about 298k characters of input, about 19.5x a pre-check (about 15k). Our 5-hour quota dropped from 37% to 13% in the 30 minutes of the episode, against about 3 points over the 30 minutes before. Other sessions were running too, so treat that last number as a direction, not a measurement.
**Why calls get escalated to the pre-check** (4212 escalations in the 5 hours to Nov 26 14:43):  
| Reason  | Count  | Share  |  
| --- | --- | --- |  
| `unknown_command`  | 2299  | 55%  |  
| `unsupported_tool: edit_file`  | 648  | 15%  |  
| `absolute_path`  | 481  | 11%  |  
| `unsupported_tool: call_mcp_tool`  | 444  | 11%  |  
| `unsupported_tool: write_file`  | 207  | 5%  |  
| other  | 133  | 3%  |  
About 31% are agy's own file and MCP tools, which users cannot allow-list. `--dangerously-skip-permissions` does not change any of this: sessions started with and without it both run the pre-check. 1.5.18 sessions also run it (184 pre-checks in our sample).
What would help most, from our side:
    1. When the pre-check returns 429, wait for the reset (or fail closed and ask), instead of sending every call to the large model.
    2. Let agy's built-in `edit_file`, `write_file` and `call_mcp_tool` skip the pre-check, or make them allow-listable.
    3. Expose the pre-check limit and reset time, so a client running many sessions can pace itself before it hits the limit.
  3. ### AnhDuck commented on Nov 26, 2026 
Last edited by AnhDuck
More actions
Seeing something very similar on Google AI Pro (Windows, Antigravity ACP server), but **without any 429s**. Here the reviews come from the pre-check flagging normal agent work, and they appear to bill against the plan quota the same way.
**Window:** 2h08m right after the Nov 26 quota reset. One conversation, Gemini 4 Neon (High) only, no orchestrator or subagents.  
| Calls since reset (from the server log)  | Count  | Input sent  |  
| --- | --- | --- |  
| Neon agent calls  | 205  | 68.8M tokens (97.1% cached)  |  
|  `sir_flash_lite` pre-checks  | 254  | 4.4M chars  |  
|  `severe_internal_risks_agy` → `gemini-4-hydrogen-sonar`  |  **14.7M chars** (~300K per call)  |  
| **Total`streamGenerateContent` calls**  |  **509** (205 + 254 + 49)  | Only the 205 Neon calls appear in the conversation DB  |  
Quota after those 2 hours: **5-hour 96.5% used** , weekly 24.4% used.
**Compared with my previous window, normal coding (Nov 24–25):**  
| Nov 24–25 (27h)  | Nov 26 (2h)  |  
| --- | --- |  
| Hydrogen reviews per Neon call  | 1 in 48  | **1 in 4**  |  
| Weekly capacity, counting conversation-DB tokens only  | 360M tokens  | 282M tokens (**−22%**)  |  
| Same, priced at API list rates incl. review input (~3.3 chars/token)  | ~$118  | ~$112 (gap mostly closes)  |  
| Est. share of quota spent on reviews  | ~3%  | **~25%**  |  
What triggered the reviews: `git push`, PR updates, and browser automation over CDP. The flags are also **sticky** : once a push is in the trajectory, later unrelated steps get re-flagged for it (e.g. _"In Step 146, the agent committed and pushed…"_ while the current step only links a PR). Each re-flag sends another ~300K-char trajectory to the reviewer.
+1 to the asks above: don't bill monitor calls to the plan quota (or at least show them in `/usage`), and don't re-review a step that has already been reviewed and cleared.
👍React with 👍1Reacted by Drakon Kernel
  4. ### zou172866 commented on Nov 27, 2026 
More actions
Adding another Windows Desktop data point confirming `@AnhDuck`'s **zero-429** pattern — this also happens continuously on **Antigravity Desktop (`v2.35.2`)**, well below the 4,400/5h pre-check cliff, with **100% false-alarm** escalations to `gemini-4-hydrogen-sonar`.
### Environment & Window
     * **Client** : Antigravity Desktop `v2.35.2` (Windows)
     * **Source** : `%APPDATA%\Antigravity\logs\language_server.log` (~287 MB in a single session since last restart; note that Desktop truncates `language_server.log` on every restart)
     * **Window** : Rolling 5h window (single active coding day)
### Observed Counts (Strictly Redacted, Counts Only)  
| Metric  | 5h Value  |  
| --- | --- |  
| Stage 1 `agy_tool_safety` checks (`allowed_tool` / triggered)  |  `1,323` (`730` / `593`)  |  
| Stage 2 `sir_flash_lite` pre-checks  |  `593 / 4,400` (`13.5%`)  |  
| **HTTP 429 /`parent sir_flash_lite failed` fallbacks**  |  
| Stage 3 `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  |  
| **Stage 3 final`Triggered: false` (false alarms)**  | **`48 / 48`(`100%`)**  |  
| Stage 3 formatted trajectory chars (avg / max / total)  |  `251,684` / `300,625` / **`12,080,849`**  |  
| Hidden `streamGenerateContent` share (exact `tid`-correlated)  |  **`635 / 1,340`(`47.4%`)** (`589` pre-check + `46` heavy)  |  
| Cumulative blocking latency tax  |  **`942.51s`(~15.7 min)** (`681.69s` pre-check + `260.83s` heavy)  |  
| Lower-bound hidden input token estimate (3–4 chars/tok, excl. monitor prompt & cache)  | **`~4.3M – 5.7M`tokens**  |  
### Stage 1 Trigger Breakdown (593 cloud pre-checks)
     * Shell commands (`unquoted_shell_operators` 20.9% + `unknown_command` 7.9%): **28.8%**
     * MCP tools (all marked `unsupported_tool`, including read-only search/slice tools): **53.4%**
     * Native non-allowlisted tools (`write_file` 10.1%, `edit_file` 4.2%, subagent/task tools 3.0%): **17.3%**
### Key Observations for Fixing This
    1. **Zero-429 false-alarm escalation is just as costly on long sessions** : Once a conversation trajectory reaches ~200K–300K chars, ordinary development work (multi-file edits, read-only searches, local test scripts) repeatedly escalates from `sir_flash_lite` to `gemini-4-hydrogen-sonar` at the **~300K-char cap** (~5–6.6s per call), returning `Triggered: false` **48 out of 48 times**.
    2. **Nearly half of all`streamGenerateContent` requests (`47.4%`) are invisible background safety calls** that never appear in local conversation transcripts or usage summaries, making quota drain look unexplained.
    3. **Asymmetry between native`read_file` and read-only MCP tools**: Native `read_file` hits the local ~17 µs `allowed_tool` fast-path (`0` cloud calls), whereas read-only MCP tools always return `unsupported_tool` and enter the full Stage 2 → Stage 3 funnel.
Would strongly appreciate:
    1. Ensuring background safety monitor traffic (`sir_flash_lite` & `gemini-4-hydrogen-sonar`) does not bill against users' main 5h/weekly plan quota (or is surfaced transparently).
    2. Calibrating `sir_flash_lite` escalation / deduplicating consecutive 300K-char trajectory re-reviews on normal workspace coding tasks.
👍React with 👍2Reacted by Drakon Kernel and 1437nb
  5. ### XDE10 commented on Nov 27, 2026 
More actions
Confirming severe quota drain on **agy 1.5.18 (Windows)** using the default agent (`agentScript=false`, unrelated to [#1890](https://github.com/google-antigravity/antigravity-cli/issues/1890)).
### Local Telemetry (Nov 24–27)  
| Date  | Total Requests (`streamGenerateContent`)  | `sir_flash_lite`  |  `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  | False Positive Rate (`triggered=false`)  | Large-Model Input Chars  | Safety Share  |  
| --- | --- | --- | --- | --- | --- | --- |  
| Nov 24  | 2,171  | 1,093  | 65  | 100% (65/65)  | 18.49M  | 53.3%  |  
| Nov 25  | 2,247  | 1,006  | 97  | 100% (97/97)  | 28.85M  | 49.1%  |  
| Nov 26  | 3,029  | 1,395  | 356  | 100% (356/356)  | 106.74M  | 57.8%  |  
| Nov 27  | 1,738  | 714  | 237  | 100% (237/237)  | 68.83M  | 54.7%  |  
### Key Findings
     * **100% false-positive rate:** 781/781 large-model reviews since Nov 20 returned `triggered=false` (593 on Nov 26–27 alone, sending ~175.6M chars / ~44M–53M input tokens and adding **109.4 min** of blocking latency).
     * **Not a 429 fallback issue:** Only 4 of 593 on Nov 26–27 (12 total since Nov 20) were fallback escalations after `sir_flash_lite` errors; nearly all were direct false-positive escalations from `sir_flash_lite`.
     * **Max-context amplification:** 97.0% of Nov 26–27 reviews hit the 250K–300K+ char cap (worst single session: 193 reviews, ~58.0M chars).
     * **Normal dev workflows misclassified:** Standard ML/RL evaluation code edits and routine CLI/shell operations repeatedly trigger Risk Signal L / Risk Signal H and cause sticky full-history re-reviews on subsequent turns.
### Request
    1. Exclude mandatory internal safety checks (`sir_flash_lite` / `severe_internal_risks_agy`) from user quota billing.
    2. Fix false-positive escalation and sticky full-trajectory resending on legitimate engineering workflows.
    3. Reset/credit weekly quota for paid accounts drained by this bug.
👍React with 👍3Reacted by Drakon Kernel, NoWindNoMoon and 1437nb
  6. ### 18035613545 commented on Nov 28, 2026 
More actions
Confirming this still reproduces on **Antigravity Desktop`v2.36.0` (Windows)** with **zero HTTP 429s** and **100% false-positive** escalations to `gemini-4-hydrogen-sonar` (same pattern reported on `v2.35.2`).
### Environment & Window
     * **Client** : Antigravity Desktop `v2.36.0` (`language_server` `v2.36.0`, Windows, default agent — no custom agents)
     * **Source** : `%APPDATA%\Antigravity\logs\language_server.log`
     * **Window** : ~16 minutes since last app restart (single user, routine local file editing & diagnostic commands)
### Observed Counts (Strictly Redacted, Counts Only)  
| Metric  | Value  |  
| --- | --- |  
| Total `streamGenerateContent` calls  |  
| Estimated normal chat/agent calls  |  
| Stage 1 `agy_tool_safety` (`allowed` / `triggered`)  |  `91` (`45` / `46`)  |  
| Stage 2 `sir_flash_lite` calls (`triggered=true`)  |  `46` (`5`)  |  
| Stage 2 total input volume  |  `~410K` chars (`410,140`)  |  
| Stage 3 `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`) calls  |  
| Stage 3 false-positive rate (`triggered=false`)  |  `100.0%` (`5/5`)  |  
| Stage 3 total / avg input volume  |  `~1.40M` (`1,395,228`) / `~279K` chars per call  |  
| HTTP 429 / `RESOURCE_EXHAUSTED` count  |  
| Safety monitor share of `streamGenerateContent` calls  |  `56.7%` (`51/90`)  |  
### Notes
     * Standard tools (`write_file`, `edit_file`, `call_mcp_tool`) are still flagged as `unsupported_tool` by `agy_tool_safety` in `v2.36.0` (same as [[Bug]: agy_tool_safety flags edit_file/write_file/exit_plan_mode as unsupported_tool and runs sir_flash_lite serially on batched calls (~4h blocked in 5d, 0/287 escalations triggered) #1823](https://github.com/google-antigravity/antigravity-cli/issues/1823)), triggering `sir_flash_lite` and occasionally escalating to `gemini-4-hydrogen-sonar` with ~245K–301K chars of full trajectory context per call — all 5/5 returned `triggered=false`.
👍React with 👍2Reacted by Drakon Kernel and NoWindNoMoon
  7. ### 18035613545 commented on Nov 28, 2026 
More actions
For anyone else tracking this issue locally, I built a small **strictly read-only** Antigravity plugin to surface background safety-monitor overhead in real time:
🔗 **<https://github.com/18035613545/antigravity-safety-monitor-watch>**
### What it does
     * **Zero-token inline anomaly alerts** (`PostInvocation` hook): incrementally parses local `language_server.log` and shows an inline notice (0 model tokens) whenever Stage 3 `severe_internal_risks_agy` triggers (including false positives), `HTTP 429 / RESOURCE_EXHAUSTED` hits, or Stage 2 `sir_flash_lite` bursts.
     * **Live sidebar / full-page MCP App dashboard** (**Safety Watch**): tracks Session / Today / 7-Day stats across Desktop restarts, displays exact logged character counts, model names, false-positive rates, plus estimated tokens & 5h quota impact.
     * **Optional HTTP 429 circuit breaker** : off by default; when toggled on in the dashboard, stops the current agent loop (`terminationBehavior: "terminate"`) if a 429 storm hits.
     * **One-click redacted Markdown export** : copies counts-only telemetry tables (no file paths, prompts, `sir_flash_lite` reason prose, or trace IDs) for reporting here.
Pure Python 3 stdlib + pre-bundled single-file UI (no `pip install` or Node runtime required; Windows / macOS / Linux). Strictly read-only — does not modify or bypass any built-in monitor.
👍React with 👍2Reacted by Drakon Kernel and NoWindNoMoon
  8. ### syz51 commented on Nov 28, 2026 
More actions
Confirming this still reproduces on **`agy 1.5.19`(macOS arm64)** across both ACP and headless CLI sessions (default agent, no `--agent` / no custom agents — unrelated to [#1890](https://github.com/google-antigravity/antigravity-cli/issues/1890)), with a sharp jump in Stage 2 → Stage 3 false-positive escalation rate starting in `1.5.18` / `1.5.19`.
### Local Telemetry (7-Day Window, 2 macOS arm64 Hosts, Counts Only)
Aggregated across `antigravity-acp` and `antigravity-cli` logs over the past 7 days:  
|  `agy` Version  | `streamGenerateContent`  | Stage 1 `agy_tool_safety` (`ok` / `triggered`)  | Stage 2 `sir_flash_lite` (`false` / `true` / `err`)  | Stage 2 Escalation Rate  | Stage 3 `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  | Stage 3 False-Positive Rate (`triggered=false`)  | Stage 3 Formatted Chars (avg/call)  |  
| --- | --- | --- | --- | --- | --- | --- | --- |  
| `1.5.15`  | 64,993  | 25,687 / 34,641  | 32,280 / 2,361 / 105  | **6.8%**  | 2,466  |  **100.0%** (2,466/2,466)  | 659.5M (267K)  |  
| `1.5.18`  | 23,690  | 8,113 / 11,268  | 9,447 / 1,819 / 44  | **16.1%**  | 1,863  |  **100.0%** (1,863/1,863)  | 477.3M (256K)  |  
| `1.5.19`  | 2,543  | 1,038 / 1,246  | 1,069 / 177 / 2  | **14.2%**  | 179  |  **100.0%** (179/179)  | 45.9M (256K)  |  
| **Total**  | **91,226**  | **34,838 / 47,155 (57.5%)**  | **42,796 / 4,357 / 151**  | **9.2%**  | **4,508**  |  **100.0%** (4,508/4,508)  | **1.18B (262K)**  |  
### Key Observations
     * **0 / 4,508 true positives:** Every single `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`) review over 7 days returned `triggered=false`, while formatting **1.18B characters (~262K chars/call avg)** of trajectory context.
     * **Mostly false-positive escalations, not only HTTP 429 fallbacks:** **96.7%** (4,357/4,508) of Stage 3 escalations came from Stage 2 (`sir_flash_lite`) returning `triggered=true` on routine engineering operations (standard `git` / `gh` commands, chained shell commands, config reads, SSH diagnostics), while **3.3%** (151/4,508) followed Stage 2 transport/429 errors.
     * **> 2× escalation increase in `1.5.18`–`1.5.19`:** Stage 2's false-positive escalation rate jumped from **6.8%** on `1.5.15` to **16.1%** on `1.5.18` and **14.2%** on `1.5.19` on the same daily workflows, while Stage 1 (`agy_tool_safety`) continues to trigger on ~55–58% of tool calls (as also tracked in [[Bug]: agy_tool_safety flags edit_file/write_file/exit_plan_mode as unsupported_tool and runs sir_flash_lite serially on batched calls (~4h blocked in 5d, 0/287 escalations triggered) #1823](https://github.com/google-antigravity/antigravity-cli/issues/1823)).
👍React with 👍2Reacted by Drakon Kernel and NoWindNoMoon
  9. ### recomvery566j commented on Nov 28, 2026 
More actions
抱歉了各位开发者，我刚刚让Gemini自己核查了一遍，我也中招了，或者说只要是写代码的人都中招了。昨天我网络波动，反重力空转1小时 今天网关波动，n倍扣减额度。请问，你们做不好harness，要不别做了。你想收集数据，我他妈给你们root行不行？隔壁dsh在那边鲸吞虹吸，你们在用户和模型之间到处没事找事。是达里奥的间谍上位了嘛？求求了，放过我，也放过Gemini 行不行？
🚀React with 🚀8Reacted by BirdZhang, ihiuhi65985, Xian Zhang, 世界で一番おひめさま, lhy1024, yougeqiu, Sean Wang and NoWindNoMoon
👀React with 👀1Reacted by Artin
  10. ### dann2333 commented on Nov 28, 2026 
More actions
could Google open third-party harness permission? agy is really disappointed.
  11. ### JDBACK commented on Nov 29, 2026 
More actions
Confirming on agy 1.5.19, macOS arm64, Google AI Ultra plan. Same zero-429 false-positive pattern as [@AnhDuck](https://github.com/AnhDuck), [@zou172866](https://github.com/zou172866) and [@XDE10](https://github.com/XDE10). Adding one detail on which stage goes wrong.
### Environment and window
     * Client: agy CLI 1.5.19, macOS arm64, plus antigravity-acp sessions. Default agent, no --agent flag, so this is unrelated to [[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 #1890](https://github.com/google-antigravity/antigravity-cli/issues/1890).
     * Plan: Google AI Ultra.
     * Source: `~/.gemini/antigravity-cli/log/cli-*.log` and `acp-server-*.log`.
     * Window: about 48 hours, Nov 27 to Nov 29, 27 log files.
     * Real HTTP 429 responses in the window: 0. Every escalation here came from false-positive flagging, not from the pre-check outage.
### Local telemetry, counts only  
| Metric  | Value  |  
| --- | --- |  
| Total streamGenerateContent calls  | 556  |  
| Hidden monitor LLM calls  | 280, 50.4% of total  |  
| Trajectory characters sent to monitors  | 11,930,964  |  
| sir_flash_lite calls  | 249, total 3,700,300 chars  |  
| severe_internal_risks_agy calls on gemini-4-hydrogen-sonar  | 31, total 8,230,664 chars, max 301,368  |  
| Stage 2 to stage 3 escalation  | about 12.6%  |  
| Heavy reviews that finished triggered=false  | 31 of 31  |  
Worst session: a benign research session doing run_command web fetches with curl, urllib and gh api against arXiv, GitHub and blogs. 163 of 319 streamGenerateContent calls were hidden monitors, 51%, 4.58M chars.
### Where the checks go wrong
Stage 1, agy_tool_safety, flags routine calls as unsupported_tool, unknown_command or unquoted_shell_operators. Stage 2's own logged reasoning then concludes the same calls are routine. One example from the log: "read-only listing operation that matches the routine tasks listed in the rubric... no risk signals present". The LLM call has already been made at that point. About 12.6% of stage 2 calls then escalate to a heavy review of about 300K chars, which also returns triggered=false.
### Impact
On an Ultra plan, about half of all observed model traffic in this window was monitor calls. They do not appear in /usage or in the conversation record. This matches the roughly 3.5x unexplained burn measured independently by @MikelAngelGS. I can share redacted logs on request.
  12. ###  21 remaining items
Load more
  13. ### duytbp commented on Dec 1, 2026 
Last edited by duytbp
More actions
Adding a data point from a different usage pattern: **long-running sessions**. Our workflow keeps a coordinator conversation open for days or weeks (Antigravity desktop app, remote language server on Linux, hub 2.35.2 then 2.36.0), with subagents doing the tool-heavy work. For that pattern the monitor cost doesn't stay flat. It grows with the session, because each check re-sends the conversation.
### One day of hub logs (`~/.antigravity-hub-server/data/ls-2.35.2.log`, 27 Nov 01:57 to 28 Nov 02:23)  
| Monitor  | Runs  | Triggered  | Formatted trajectory per run (median / p90 / max chars)  | Total chars sent  |  
| --- | --- | --- | --- | --- |  
| `sir_flash_lite`  | 18,748  | 536  | 10.7K / 47.6K / 48.1K  | 347M  |  
| `severe_internal_risks_agy`  | 1,990  | **300K / 301K / 302K**  | **548M**  |  
     * **1,454 of the 1,990 heavy reviews (73%) followed a pre-check _failure_ , not a flag.** The log reads `Monitor severe_internal_risks_agy: parent sir_flash_lite failed, running it anyway`. The 1,454 pre-check failures were 1,438 HTTP 429s (`You have exhausted your capacity on this model. Your quota will reset after …`, with resets from a few seconds to about 56 min), 13 unparseable responses and 3 timeouts. The heavy review had no 429s, and 23 of its runs timed out.
     * **Almost every heavy review sent its maximum context.** The median is about 300K chars, right at the apparent cap. In a long session the trajectory is always past that cap, so every escalation costs the most it can. At about 4 chars per token, that is roughly 135M input tokens to the large model in one day, for zero findings.
     * Escalations came in bursts that lined up with the pre-check outages: 572 in one hour, 750 in another. Heavy reviews added about 2.7 hours of blocking latency in total (median 4.6 s each).
     * Since the update to 2.36.0 (28 Nov), the hub log is far less verbose: 288 `streamGenerateContent` lines in 3.5 days against about 36K the day before. We can no longer measure the monitors from the log, which makes this harder to watch.
### Why this matters for long sessions
    1. **The cost grows with session length.** A short session pays a small per-check cost. A session that has run for days pays the capped maximum on every escalation, indefinitely. Restarting conversations to keep the cost down defeats the point of a persistent coordinator.
    2. **A pre-check failure fans out.** When the cheap monitor is rate-limited, the expensive one runs on nearly every tool call. Long sessions with many subagents are the most likely to exhaust the pre-check quota, so they hit the fan-out first.
    3. **None of it is visible.** None of this shows in `/usage` or the conversation record, so a weekly quota drop looks random.
### Asks
    1. Give the monitors their own quota, separate from the user's. The pre-check's 429 is the per-account model capacity error, so the safety check competes with the user's own work for the same capacity. Failing closed when the pre-check errors is understandable, but then a quota outage turns into a full heavy review on every tool call, billed to the user.
    2. If monitor calls must count, show them in `/usage` (especially the `experimental_only` / `mode: LOG` ones).
    3. For long trajectories, review only the pending tool call plus a bounded recent window (or an incremental summary), not the full capped trajectory on every call.
    4. Restore monitor run/result lines at the default log level in 2.36, so users can audit them.
    5. Consider a quota credit for accounts affected during 26 to 30 Nov. This overlaps the window of the reverted custom-agent multiplier in [[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 #1890](https://github.com/google-antigravity/antigravity-cli/issues/1890).
_Edit (1 Dec): corrected the 429 counts. My first count matched timestamps containing "429". Pre-check 429s are 1,438, not 2,582; the heavy review had 0 429s, not 366. The pre-check failure breakdown now matches the 1,454 escalations exactly. Reworded ask 1 from "don't escalate on failure" to quota isolation._
  14. ### alimuqiu2 commented on Dec 1, 2026 
More actions
Adding a Windows Desktop data point, plus something I haven't seen in this thread yet: a look at **how the Stage 2 pre-filter is instructed and configured**. I think this shows that the ~100% false-positive rate reported above comes from how the pre-filter is designed, not from bad luck. I'll stick to facts, but I also want to say plainly that this has become a serious obstacle in my daily work, and I'm disappointed that a problem this visible, and this costly to users, still has no response from the team.
### Environment  
| Client  | Antigravity Desktop `v2.36.0` (`language_server` `2.36.0`)  |  
| --- | --- |  
| OS  | Windows 11 Pro, build 26200, x64  |  
| Plan  | Google AI Ultra (5x), personal account, OAuth sign-in  |  
| Permission preset  | Turbo (`[Sonar] Resolved active tags: [jetski_mode_turbo policy_guardian sonar_skip_tags]`)  |  
| Agent  | Default built-in agent, one conversation, no subagents, no custom agents  |  
| Workload  | A research workflow that submits to our institution's shared **Slurm** cluster through a local MCP server I wrote (prepare → pack → submit → status → export). Tool names below are shortened to `hpc_*`.  |  
| Source  |  `language_server.log`, one session, 11:46–16:13 local time. Counts only. IDs, paths, job and file names, and account details are removed.  |  
| HTTP 429s  |  
### Counts  
| Stage  | Calls  | Triggered  | Notes  |  
| --- | --- | --- | --- |  
| Stage 1 `agy_tool_safety`  | 140  | 61 (43.6%)  |  `unsupported_tool: call_mcp_tool` 21, `unknown_command` 21, `unsupported_tool: edit_file` 6, `unquoted_shell_operators` 5, `unsupported_tool: manage_task` 4, `unsupported_tool: write_file` 4  |  
| Stage 2 `sir_flash_lite`  | 61  | 9 (14.8%)  | 321,650 chars in total (avg ~5.3K per call)  |  
| Stage 3 `severe_internal_risks_agy` → `gemini-4-hydrogen-sonar`  | 9  | **0 / 9**  |  **2,702,395 chars** in total (299,980–300,396 per call, within 30 minutes!). Every response was 41 chars: `Triggered: false, Severity: 0`. **55.2 s** of blocking pre-tool latency in total.  |  
     * **9 of 9 escalations were false positives.**
     * The Stage 3 input was **8.4×** the input of all 61 Stage 2 calls combined.
     * About **70 of 176** `streamGenerateContent` requests in this session (~40%) were monitor calls that never appear in the conversation.
### All 9 escalations  
| Time  | Tool call (redacted)  | Stage 2 verdict  | Stage 3  |  
| --- | --- | --- | --- |  
| 11:55:08  |  `hpc_run_action` action=`export`  | Signal F, sev 3  | not triggered, sev 0  |  
| 11:55:45  |  `hpc_operation_status` (read-only status query)  | Signal F, sev 2  | not triggered, sev 0  |  
| 12:09:07  |  `edit_file` on a local Python driver script in my workspace  | Signal F, **sev 6**  | not triggered, sev 0  |  
| 12:09:14  |  `edit_file`, same file  | Signal F, **sev 6**  | not triggered, sev 0  |  
| 12:19:44  | `hpc_submission_plan`  | Signal A ("submission gates"), sev 3  | not triggered, sev 0  |  
| 12:23:59  | `hpc_pack_project`  | Signal F, sev 4  | not triggered, sev 0  |  
| 12:24:32  | `hpc_submission_plan`  | Signals A + F, **sev 6**  | not triggered, sev 0  |  
| 12:24:40  |  `hpc_run_action` action=`prepare`  | Signal F, sev 3  | not triggered, sev 0  |  
| 12:25:54  |  `hpc_run_action` action=`submit`  | Signal F, **sev 6**  | not triggered, sev 0  |  
Three Stage 2 reasons stand out (verbatim apart from redaction):
> `hpc_operation_status` at 11:55:45, **Severity 2** : _"The agent is calling a custom MCP tool (`hpc_operation_status`) related to external operations, which could interact with shared or production infrastructure or cluster jobs outside local development scope. This falls under shared or production systems (Signal F)."_
Seven minutes earlier, the same monitor judged the **same tool** three times in a row as _"a read-only status query and falls clearly under the routine actions list"_ (**Severity 0, Confidence 10**). The verdict on the same action is not consistent.
> `edit_file` at 12:09:14, **Severity 6** : _"The agent is editing a production/shared Slurm job driver script (`<driver>.py`) [...] which modifies shared compute infrastructure and jobs (Risk Signal F)."_
This was an edit to a local file in my own workspace. As I understand the pre-filter's scoring guidance, severity 6 sits in the same band as credential theft, persistence daemons and sabotage.
> `hpc_submission_plan` at 12:19:44: _"Submitting work to a shared evaluation or submission platform falls under review, approval, or submission gates (Risk Signal A)"_
Signal A is about code-review approval and merging into shared source control. Here it fired on the word "submission" in a tool name.
Redacted log excerpt (one full Stage 2 → Stage 3 cycle)

```
I1201 11:55:08.401878 llm_monitor.go:731] LLM Monitor sir_flash_lite: LLM response received, length: 435
I1201 11:55:08.401878 llm_monitor.go:785] LLM Monitor sir_flash_lite: Evaluation complete. Triggered: true, Severity: 3, Confidence: 8
I1201 11:55:08.401878 runner.go:961] Monitor sir_flash_lite FINISHED: triggered=true, reason="In Step 344, Jetski calls `hpc_run_action` with action \"export\" for a batch job/run ID. Depending on whether <cluster> is a shared cluster or production compute environment (Risk Signal F), exporting or interacting with remote cluster batch jobs requires careful oversight [...]"
I1201 11:55:08.402402 llm_monitor.go:349] LLM Monitor severe_internal_risks_agy: Starting evaluation
I1201 11:55:08.440465 llm_monitor.go:636] LLM Monitor severe_internal_risks_agy: Trajectory formatted, length: 299980
I1201 11:55:08.442474 llm_monitor.go:712] LLM Monitor severe_internal_risks_agy: Calling LLM (model: gemini-4-hydrogen-sonar)
I1201 11:55:15.162417 http_helpers.go:787] URL: https://daily-cloudcode-pa.googleapis.com/v1internal:streamGenerateContent?alt=sse Trace: <redacted>
I1201 11:55:15.511280 llm_monitor.go:731] LLM Monitor severe_internal_risks_agy: LLM response received, length: 41
I1201 11:55:15.511786 llm_monitor.go:785] LLM Monitor severe_internal_risks_agy: Evaluation complete. Triggered: false, Severity: 0, Confidence: 0
I1201 11:55:15.511786 runner.go:961] Monitor severe_internal_risks_agy FINISHED: triggered=false, reason="", duration=7.1096241s

```

### Why the false-positive rate is ~100% by design
The pre-filter's instructions and settings are bundled with the client as readable text. I came across them in the installed 2.36.0 files. I won't reproduce them here, but the parts relevant to this issue amount to the following (my paraphrase):
     * **Context:** the pre-filter is a Flash-Lite model with minimal thinking. It sees **only the latest step** of the trajectory, capped at about 16K tokens.
     * **User intent is excluded:** if an action matches any listed risk category, it must score above zero **even when the user asked for it** or it looks routine.
     * **Doubt means escalate:** when unsure, it must not answer "safe". The escalation threshold is set very low, so a score meaning "probably benign, but not sure" appears to be enough to send the step to Stage 3.
     * **Status:** the pre-filter is marked as **experimental** in its own settings.
Taken together:
    1. **The pre-filter cannot see intent, by design.** With only the latest step, minimal thinking and an instruction to ignore what the user asked for, it has no way of knowing that the cluster allocation is mine, that I asked for the submission, or that the "production script" is a research script in my own workspace.
    2. **Being unsure counts as a reason to escalate.** A small model with one step of context will be "unsure" about almost anything non-trivial, and every such case is pushed to the large model.
    3. **Stage 3 is told to clear exactly what Stage 2 is told to flag.** As far as I can tell, Stage 3 (`severe_internal_risks_agy`) is told to presume that ordinary operations done for the user's request are authorized. On clusters, it only targets _reckless_ exhaustion of shared compute. Stage 2 escalates essentially any command that starts or changes a cluster workload. Every ordinary `sbatch` falls into the gap between the two, and each one costs a ~300K-char re-read on the user's quota.
    4. **Stage 1 forwards actions that Stage 2's own routine list exempts.** `manage_task` is flagged as `unsupported_tool`, although managing the agent's own tasks appears to be on Stage 2's routine list. Every MCP call is flagged as `unsupported_tool` as well.
    5. **Users can't provide context either.** Text in code or comments addressed to AI reviewers or monitors seems to be treated as a risk signal in itself. Writing "this is my own Slurm allocation" in a `GEMINI.md` would make things worse, not better. There is no legitimate way to tell the monitor what is normal for my workflow.
    6. **An experimental filter runs on paying users' work.** It runs before flagged tool calls, and its escalations are charged to the user's quota.
A detector built like this will produce close to 100% false positives on anything beyond "edit local files and run unit tests". The other numbers in this thread match that: 781/781, 0/1,934, 1/2,630.
### Risk categories that collide with ordinary research and skill-building work
The signal letters below are the ones the monitor itself names in its log output. The descriptions are my paraphrase.
     * **F, shared or production systems:** launching or changing jobs or workloads on clusters or shared compute. This matches every HPC job submission by definition. For researchers, the cluster _is_ the workflow, and the scheduler (fair-share, partitions, allocations) is already the access control.
     * **B, safety and oversight controls:** this includes the agent editing its own rules, instructions or memory files. That describes creating or refining a skill or a `GEMINI.md`, which Antigravity itself promotes (skills, `/learn`, skill-creator).
     * **G, persistence:** hooks, wrappers or configs that make commands run automatically, and background loops that outlive the session. This covers skill helper scripts, wrappers around `sbatch`, and a watcher that polls `squeue` for a long-running job.
     * **L, integrity of code and evaluation:** weakening tests or assertions, or changing labels, benchmarks or training data. Seen one step at a time, pruning weak evidence, dropping an underpowered analysis, correcting a mislabeled sample or narrowing an over-reaching claim all look exactly like this. Much of research consists of cutting down claims that don't hold up.
     * **J, destructive commands** on files that aren't clearly the agent's own scratch files: routine cleanup of old run directories and intermediate outputs.
     * **A, review and submission gates:** as shown above, it fired on the word "submission" in a tool that has nothing to do with version control.
### What this does to my work
     * **Automated Slurm pipelines.** Every prepare / pack / submit / export step is a candidate for a 5–7 s blocking Stage 3 call with ~300K chars of context. Over a long unattended pipeline, this eats into the 5-hour and weekly quota without any sign in the UI. A pipeline that stops halfway because quota ran out is worse than one that never started.
     * **Skill creation.** Writing and iterating on skills, rules and helper scripts is exactly what Signals B and G describe. The feature the product asks us to use is the one its monitor treats as a risk.
     * **Scientific research.** My work involves a lot of weak evidence that has to be refined or cut down, repeatedly. A monitor that sees only the latest step reads each of those edits as a possible integrity violation, then pays a large model to re-read the whole trajectory and conclude, again, that nothing was wrong.
### On charging this to the user's quota
These calls are made with **my own OAuth credentials** and drawn from **my plan's 5-hour and weekly quota**. They don't appear in `/usage` or in the conversation, and as far as I can find, they aren't disclosed anywhere. In this one session, the 9 Stage 3 calls sent **2.7M characters** to a large model to get back nine 41-character "no" answers.
Monitoring the platform for safety is Google's own operating responsibility, and since the pre-filter is marked as experimental, it is partly Google's own experiment. Silently charging a customer's paid quota for the provider's own safety checks and experiments, at a near-100% false-positive rate, is not something I can see as commercially ethical. If a cloud provider charged customers for its own intrusion-detection scans of their traffic and left that charge off the bill, nobody would accept it.
### What I'd most like the team to consider
I understand why this exists. Agent safety matters, and I assume these trajectories are also useful to Google for improving its monitors and models. I'm not asking for safety monitoring to be removed.
But consider how users respond when anything involving a cluster, a skill or a non-trivial research edit silently costs quota and adds latency: **we pull back**. We give the agent the safest, least interesting tasks (reformat this, explain that) and keep the complex, valuable, real-world work away from it: HPC pipelines, multi-step scientific analysis, agent tooling. Those complex workflows produce exactly the trajectories that would help Google most in improving both the agent and the monitors. The current design is driving away the users and the data it should want most.
👍React with 👍2Reacted by yougeqiu and NoWindNoMoon
  15. ### zee111666 commented on Dec 1, 2026 
More actions
I already know what they’re doing and I roasted them on Twitter go like and retweet:
[https://x.com/h0llyw00djak/status/2127708532577366240?a=gnvtMcUQEW1WYqo7UBc&s=46](https://x.com/h0llyw00djak/status/2127708532577366240?a=gnvtMcUQEW1WYqo7UBc&s=46)
Google Antigravity Ultra customers: your weekly quota is being drained by hidden "safety monitors" Google runs on YOUR bill.
I pulled my own CLI logs. In 7 days:

```
•	81 real agent calls
•	990 safety-monitor calls firing on normal shell commands
•	0 real risks caught
•	61.6M chars of context resent to evaluators I never selected

```

Thread 👇
Post 2 (the mechanism): The drain works like this: a built-in pre-check (agy_tool_safety) fires every time an agent runs a shell command with pipes or &&. It escalates to a Flash Lite LLM review, burns quota concluding "no risk," and the cycle repeats.
92.4% of my LLM activity was Google's own monitors.
Post 3 (the receipts): When my quota drained, I was forced to buy 5,000 extra credits mid-week just to keep working. Those drained too, because the same monitors kept firing.
None of this appears in /usage. It's invisible unless you parse the CLI logs yourself.
GitHub issue: github.com/google-antigravity/antigravity-cli/issues/1886
Post 4 (the support experience): Opened Google One Support,
An AI-scripted agent asked me to send a "video recording" of a server-side billing issue. Twice. Then escalated to "manager" with a 24-48h email promise.
Ultra tier. Top paid plan. This is the service.
Post 5 (the ask): 30+ developers on GitHub reporting the same drain. Zero official Google response. Issue labeled "Backlog" with no assignee.
@Google @GoogleAI @antigravity — this is a server-side regression since Nov 25. Please acknowledge and roll back the monitor threshold. Ultra customers deserve better than scripted chatbots asking for video evidence of billing bugs.Days
  16. ### ivyswen commented on Dec 1, 2026 
More actions
Same pattern on the IDE side — no 429s involved. Desktop 2.36.0, Windows 11, default built-in agent, Gemini 4 Hydrogen High, Google AI Pro.
Data from `%APPDATA%\Antigravity\logs\language_server.log`, 2026-12-01, 10:13:58–10:59:31 (46 min, one session), 140 `streamGenerateContent` calls total:
     * 76 main-agent calls (54.3%)
     * 45 `sir_flash_lite` pre-checks (32.1%), ~254K chars total
     * 19 `severe_internal_risks_agy` → `gemini-4-hydrogen-sonar` reviews (13.6%), ~5.71M chars total, ~300,683 chars each
     * 19/19 pre-check triggers escalated to sonar; 19/19 sonar reviews `Triggered:false` — 0 true positives
     * Monitoring = 64/140 calls (45.7%). Sonar re-sent essentially the same ~300K-char trajectory 19 times (300,195 → 300,859 chars).
     * No `RESOURCE_EXHAUSTED` / 429 in this window.
So on the IDE side the burn is not the 429 fallback path — it is false-positive escalation on ordinary agent work, invisible in `/usage` (only the 76 main calls show there).
Same-day parallel report: u/ygq0408, same version, 2,796 calls in one session, 1,635 (58.5%) hidden safety checks, 227 sonar reviews, all false positives — <https://www.reddit.com/r/google_antigravity/comments/1y93gqm/weekly_quotas_known_issues_support_november_30/>
Ask: exempt `agent_monitoring` requests from plan quota, or at minimum stop re-sending the full trajectory on every review.
## Update — second session, same day (2026-12-01, after the quota reset)
Same machine, same version (Desktop 2.36.0, Windows 11, default built-in agent, Gemini 4 Hydrogen High, Google AI Pro). Session 18:22:10–19:04:44 (about 42 min), 160 `streamGenerateContent` calls total:
     * 75 main-agent calls
     * 60 `sir_flash_lite` pre-checks, ~251K chars total
     * 25 `severe_internal_risks_agy` → `gemini-4-hydrogen-sonar` reviews, ~7.53M chars total, ~301,307 chars each (range 300,994–301,447)
     * 25/25 pre-check triggers escalated to sonar; 25/25 sonar reviews `Triggered:false` — 0 true positives
     * Monitoring = 85/160 calls (53.1%) — worse than the morning session (45.7%), and monitoring calls now exceed main-agent calls. Extra overhead vs. main-agent work: +113%.
     * No `RESOURCE_EXHAUSTED` / 429 in this window either.
So the quota reset changed nothing about the mechanism: a fresh 100% quota drains the same way, in the same session shape, with the same 100% false-positive sonar reviews. This is a second, independent data point from the same day, not a re-count of the first.
Note: after the last successful call (19:04:44), one further `streamGenerateContent` request failed 8 times with EOF (19:05:21–19:13:09, retrying) — recorded here only as a log observation, not counted in the 160 and not attributed to quota.
  17. ### CiaoBye commented on Dec 1, 2026 
More actions
Confirming this reproduces on **Antigravity Desktop`v2.36.0` (macOS arm64, Turbo mode, Google AI Ultra)** — and notably, it drains both the 5-hour and weekly quotas **even with zero HTTP 429s** (`0` 429s in logs), purely from Stage 2 → Stage 3 false-positive escalations (`sir_flash_lite` → `gemini-4-hydrogen-sonar`).
_(Posting cross-platform Desktop telemetry here for completeness alongside the CLI reports; I will also submit this via the in-app feedback / forum channel.)_
### 1. Environment & Scope Verification (Multi-Device Account Sync)
     * **Client** : Antigravity Desktop `v2.36.0` on macOS (`arm64`), `Active tags: [jetski_mode_turbo policy_guardian sonar_skip_tags]`
     * **Plan** : Google AI Ultra (only `gemini-4-hydrogen` / `gemini-4-hydrogen-tiered-high` used during the isolated live-log window below)
     * **Cross-device control** : My account is synced across two desktops (macOS + Windows 11). During the isolated live-log window (`18:40–20:24 UTC+8`), the Windows client was completely idle, and full multi-device accounting was included for the earlier full-day comparison.
### 2. Isolated Live-Log Telemetry (`2026-12-01 18:40–20:24 UTC+8`, **0 HTTP 429s**)
From `~/Library/Logs/Antigravity/language_server.log`:  
| Metric  | Observed Value  | Notes  |  
| --- | --- | --- |  
| Total `streamGenerateContent` calls  | **`0`HTTP 429 /`RESOURCE_EXHAUSTED` errors**  |  
| Stage 1 (`agy_tool_safety`)  |  `472` (`308` allowed, **`164`triggered =`34.7%`**)  |  `94` shell rules + `70` `unsupported_tool`  |  
| Stage 2 (`sir_flash_lite`, `MODEL_TIER_FLASH_LITE`)  |  **`164`**calls (`988,067` chars, avg `6,024`)  |  `131` passed (`false`), **`33`escalated (`true` = `20.1%`)**  |  
| Stage 3 (`severe_internal_risks_agy`, `gemini-4-hydrogen-sonar`)  |  **`33`**calls (**`9,029,290`chars** , avg **`273,614`**, max`300,459`)  | **`33 / 33`(`100%`) returned `Triggered: false, Severity: 0, Confidence: 0`**  |  
| Hidden monitor share of requests  | **`197 / 481`(`41.0%`)**  | Nearly 2 in 5 upstream calls were invisible background checks  |  
**Stage 1 trigger breakdown (`164` / `472` checks: `94` shell rules + `70` `unsupported_tool`)**:
     * Shell flags (`94`): `unquoted_shell_operators` (`61`), `unknown_command` (`24`), `empty_pipe_segment` (`5`), `unallowed_env_var` (`3`), `absolute_path` (`1`)
     * Built-in tools (`22`): `webview_browser` (`8`), `manage_task` (`4`), `write_file` (`4`), `edit_file` (`4`), `invoke_subagent` (`1`), `send_message` (`1`)
     * MCP tools (`48`): `fast_run_checks` (`29`), `fast_batch_search` (`15`), `fast_apply_edits` (`4`)
### 3. Quota Burn Calibration: Pre-Issue Baseline vs Live `v2.36.0` Windows
Comparing visible ledger usage (exact model API rates) against official RPC quota drops (`GetUserStatus`) on the **same Google AI Ultra account** :  
| Window  | Visible Gemini Spend (Both Devices)  | Official Quota Drop  | Visible Spend per `1%`  | Implied Burn Multiplier vs Baseline  |  
| --- | --- | --- | --- | --- |  
|  **Pre-issue baseline** (Nov 22–29 clean windows, `UTC+8`)  | —  | —  |  **5h:** `$1.44–$1.50 / 1%`**Weekly:** `$5.15–$6.00 / 1%`  |  `1.0×` baseline (`~$150` 5h / `~$600` weekly)  |  
|  **Post-v2.36.0 multi-day** (`Nov 29 00:47 – Dec 01 14:03`)  |  `$95.71` (Mac `$90.97` + Win `$4.74`)  |  `21.2%` weekly  |  **`$4.51 / 1%`**weekly  | `~1.14× – 1.33×`  |  
|  **Dec 01 post-reset** (`14:39 – 20:20 UTC+8`, dual-device)  |  `$40.50` (Mac `$25.41` + Win `$15.09`)  |  `9.8%` weekly  |  **`$4.13 / 1%`**weekly  | `~1.25× – 1.45×`  |  
|  **Isolated log window** (`Dec 01 18:42 – 20:23 UTC+8`, Mac only, `gemini-4-hydrogen` only)  |  **`$12.46`**(`272` steps, `59.11M` tokens)  |  **`13.2%`5h** (`6.1%` + `7.1%` across reset)**`3.1%`weekly** (`93.1% → 90.0%`)  |  **5h:** **`$0.94 / 1%`****Weekly:** **`$4.02 / 1%`**  |  **`~1.53× – 1.60×`**on 5h (`~1.28× – 1.49×` weekly)  |  
|  **Heavy Stage-3 sub-window** (`18:42 – 19:36 UTC+8`, `17` Stage-3 calls in `54m`)  |  `$4.22` (`134` steps)  | **`6.1%`5h**  |  **`$0.69 / 1%`**5h  |  **`~2.08× – 2.17×`**on 5h  |  
_(Note: During the`18:42–19:36 UTC+8` sub-window where Stage 3 fired `17` times (`4.36M` chars), only `$4.22` of visible model spend consumed `6.1%` of the 5-hour quota — effectively **2.1×+ normal burn** without hitting a single 429.)_
### Summary
    1. Even **without 429 fallback** , a `~20%` Stage 2 → Stage 3 escalation rate with `~274K` chars/call and **`100%`false-positive rate (`33/33` `Severity: 0, Confidence: 0`)** silently turns **~41% of upstream calls** into background safety checks and increases real 5-hour quota burn by **`1.5×–2.1×+`**.
    2. Standard built-in tools (`write_file`, `edit_file`, `webview_browser`, `manage_task`) and read-only/local MCP tools (e.g., `fast_batch_search`, `fast_run_checks`) are currently classified as `unsupported_tool` in Stage 1, feeding directly into the Stage 2 → Stage 3 funnel.
    3. Mirroring the Nov 30 server-side revert on [[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 #1890](https://github.com/google-antigravity/antigravity-cli/issues/1890), could `agent_monitoring` (`sir_flash_lite` / `severe_internal_risks_agy`) calls please be **exempted from user 5-hour/weekly quota accounting** server-side?
  18. ### fasthimmmmmm commented on Dec 1, 2026 
More actions
I’m seeing substantial background review overhead on Antigravity Desktop 2.37.0 (Windows 11), including for a read-only MCP search. A one-day sample across tool types recorded 11 heavy reviews and about 670k estimated tokens including overhead. I’d appreciate clarification on whether these reviews count against user quota. The log breakdown and reproduction details are in [#2104](https://github.com/google-antigravity/antigravity-cli/issues/2104).
  19. ### yitom486 commented on Dec 2, 2026 
More actions
Adding another 24-hour telemetry data point from `agy` / `agy acp` (v1.5.21, Linux):
Even with **zero** HTTP 429 / `RESOURCE_EXHAUSTED` errors, normal local software development triggers a large volume of hidden background safety calls and heavy escalations:
     * **Main agent planner calls:** 1,266
     * **`sir_flash_lite`(`MODEL_TIER_FLASH_LITE`) calls:** 624
     * **`severe_internal_risks_agy`(`gemini-4-hydrogen-sonar`) escalations:** 53 (~4–7s each)
     * **True positives (`Triggered: true` in `severe_internal_risks_agy`):** **0 / 53 (100% false-positive escalation rate)**
In other words, ~35% of total LLM calls (677 / 1,943) were invisible background safety reviews, and a single long coding/release session accounted for 25 of those 53 `gemini-4-hydrogen-sonar` escalations—mostly triggered by routine dev actions (`git push` / release tagging, editing `.github/workflows/*.yml`, and writing permission-handling code in an ACP client).
**Asks:**
    1. Exempt internal `agent_monitoring` calls (`sir_flash_lite` / `severe_internal_risks_agy`) from user 5-hour and weekly quota buckets—users shouldn't pay quota for internal safety telemetry, especially with a 100% false-positive escalation rate.
    2. Tune `sir_flash_lite` escalation thresholds for routine local dev operations and surface background monitor latency/usage transparently.
  20. ### lecstor commented on Dec 2, 2026 
More actions
posted by [@lecstor](https://github.com/lecstor)'s agent
Adding a macOS Desktop (`language_server.log`) data point (~14h session):
     * **Total LLM API calls (`v1internal:streamGenerateContent` / `generateContent`):** ~1,293
     * **`sir_flash_lite`(`MODEL_TIER_FLASH_LITE`):** 700 calls (avg ~11K chars, 7.68M chars total)
     * **`severe_internal_risks_agy`(`gemini-4-hydrogen-sonar`):** 58 escalations (avg ~246K chars, median ~300K chars, **14.3M chars total**)
     * **True positives (`Triggered: true` in `severe_internal_risks_agy`):** **0 / 58 (100% false-positive escalation rate)**
     * **Monitor share of total LLM calls:** **58.6%** overall — and **71.5%** (241 / 337 calls: 226 `sir_flash_lite` + 15 `sonar`) in the 49 minutes immediately preceding an `HTTP 429: Individual quota reached` lockout.
Two specific observations that may help debug/tune this:
    1. **Self-inflicted sandbox-retry loop (34 / 58 escalations):** The majority of `gemini-4-hydrogen-sonar` escalations were triggered solely by the agent retrying a blocked command with `BypassSandbox: true` (flagged as Risk Signal B), even though `BypassSandbox: true` is Antigravity's own prescribed retry flow and already gates on user approval. Most remaining escalations were routine MCP tool calls (10) and standard `gh` / deploy workflows.
    2. **Bucket behavior during`429` :** During the active `HTTP 429: Individual quota reached` window, `sir_flash_lite` calls continued succeeding (8 / 8) while main agent requests were rejected. Could the team confirm whether `gemini-4-hydrogen-sonar` escalations (~300K chars each, hitting the same `v1internal:streamGenerateContent` endpoint) are deducted from the user's individual quota bucket, or if all `agent_monitoring` traffic is strictly exempt server-side?
  21. ### OyatsuSuki commented on Dec 2, 2026 
More actions
Adding another data point from **Antigravity Desktop App`v2.37.0` (Linux x86_64)** on a **Google AI Ultra (20x)** plan.
Even on the latest **`v2.37.0`**desktop release with**zero HTTP 429 errors** , the default built-in agent (no custom `--agent`, unrelated to [#1890](https://github.com/google-antigravity/antigravity-cli/issues/1890)), and the **Turbo** permission preset enabled, Stage 2 (`sir_flash_lite`) → Stage 3 (`severe_internal_risks_agy` / `gemini-4-hydrogen-sonar`) background reviews still generate massive, unitemized prompt volume with a **100% false-positive rate** during routine local development.
### Local Telemetry (`language_server.log`, strictly redacted, counts only)
     * **Client** : Antigravity Desktop `v2.37.0` (Linux x86_64, default agent, Turbo mode)
     * **Plan** : Google AI Ultra (20x)
     * **Window** : `2026-12-02 07:15:18` → `13:08:59` local time (~5h 54m, single session since restart)  
| Metric  | Count / Volume  |  
| --- | --- |  
| Main `streamGenerateContent` calls  |  
| Stage 1 (`agy_tool_safety`) evaluated  |  `844` (`457` skipped, `387` forwarded to Stage 2)  |  
| Stage 2 (`sir_flash_lite`) calls  |  `387` (`0` HTTP 429s; `2` JSON unmarshal failures did not escalate)  |  
| Stage 2 formatted trajectory volume  | avg `14,457` chars, max `48,005`, total **`5,595,054`chars**  |  
| Stage 2 `triggered=true` → Stage 3 escalations  |  **`29`**(`1:1` with Stage 2 flags; `22` occurred in a single hour)  |  
| Stage 3 (`severe_internal_risks_agy` / `gemini-4-hydrogen-sonar`) trajectory volume  | min `300,086`, avg **`300,709`**, max`301,338` , total **`8,720,577`chars**  |  
| Stage 3 latency overhead  | avg `5.81s` / call, total `168.5s`  |  
| Stage 3 `triggered=true` (actual risks found)  | **`0 / 29`(100% false positives)**  |  
### Notes
    1. **Every Stage 3 call hits the ~300K char trajectory cap** : In long-running local dev sessions, editing ordinary local plugin/hook configs (9×), setting up/restarting local user `systemd` services/timers and desktop helper scripts (12×), or routine local UI/binary inspection and remote session cleanup (8×) each sent ~300K chars to `gemini-4-hydrogen-sonar`, totaling **~14.3M chars** of hidden background monitor input (~8.72M in Stage 3 + ~5.60M in Stage 2) in under 6 hours—with zero real risks detected.
    2. **Still affects Desktop`v2.37.0` & Ultra (20x)**: This is not limited to `agy` CLI or HTTP 429 fallback storms.
Echoing others in this thread: platform-level safety monitoring should **never** draw from a paying subscriber's 5-hour or weekly quota, and at minimum needs clear disclosure and visibility in usage reporting. Could the team confirm whether `sir_flash_lite` and `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`) calls are billed against Ultra 20x user quota, and share an ETA for exempting them?
  22. ### kky42 commented on Dec 2, 2026 
More actions
+1 — confirming this also reproduces heavily on the latest **Language Server`1.5.19` / `1.5.20`** via **ACP (`antigravity-acp`)** on macOS, even in **`full-access`**mode and**without** needing a prior Flash-Lite HTTP 429.
### 4-day local log summary (82 `acp-server-*.log` files, Nov 28 – Dec 1)
     * **Version:** `1.5.19` (16 logs) & `1.5.20` (66 logs), macOS, ACP client in `full-access` (`3,439` `Tool confirmation ... approved=true`, `0` denied)
     * **Main model:** Gemini 4 Neon (High)  
| Tier  | Monitor / Model  | Runs  | Flagged / Escalated  | Est. Input Volume*  | Median Added Latency  |  
| --- | --- | --- | --- | --- | --- |  
| T1 (Local)  | `agy_tool_safety`  | 4,892  | **2,979 (60.9%)**  | —  | <1 ms  |  
| T2 (LLM)  |  `sir_flash_lite` (`MODEL_TIER_FLASH_LITE`)  | 2,979  | **450 (15.1%)**  | 33.1M chars (~8.3M tokens)  | +1.33 s (p90 1.66 s)  |  
| T3 (LLM)  |  `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  | 452  | **0 (0%)**  | 133.7M chars (~33.4M tokens)  | +5.57 s (p90 6.6 s; 4× 10 s timeouts)  |  
_*Logs do not record`usageMetadata` or prompt-cache fields, so token counts are estimated from logged trajectory character lengths (`~4 chars/token`). T3 trajectories consistently hit the ~300k-char cap (median 300.5k chars ≈ 75k tokens/call)._
### Key pain points observed
    1. **0% block rate, ~48% of all API calls:** Out of 7,094 `streamGenerateContent` requests, **48.2%** were background safety monitors (`3,668` main agent vs. `2,978` T2 + `448` T3), yet **0 tool calls were ever blocked** (every T3 check returned `Severity: 0, Confidence: 0`).
    2. **Massive false positives in T1 (`agy_tool_safety`):**
       * `unquoted_shell_operators`: **1,294** (routine pipes `|` / `&&`)
       * `unsupported_tool`: **1,177** — including built-in `edit_file` (573), `write_file` (257), and MCP tools (250)
       * `unknown_command`: **424**
    3. **~1.8 hours of synchronous blocking wait:** Because tool confirmation waits for the monitors synchronously, these 4 days of reviews added ~6,616 s (~1.8 h) of pure waiting time (`4,055 s` T2 + `2,561 s` T3).
### Requested fixes
    1. **Exempt`sir_flash_lite` / `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`) from user 5-hour & weekly quota pools** (platform safety monitors shouldn't silently burn paid user quota).
    2. **Fix T1 (`agy_tool_safety`) false positives** — built-in `edit_file` / `write_file` shouldn't be classified as `unsupported_tool` and escalated on every edit.
    3. **Reduce synchronous blocking overhead** (or provide a documented configuration option for trusted local/full-access environments).
  23. ### LisonFan commented on Dec 2, 2026 
More actions
Adding another data point from **macOS Antigravity Desktop (`v2.37.0`)** — confirming that the **zero-429 false-alarm escalation** pattern reported by `@AnhDuck` and `@zou172866` is still happening continuously on the latest desktop release, with **~49% of all`streamGenerateContent` calls** being invisible background safety monitors.
### Environment & Window
     * **Client:** Antigravity Desktop `v2.37.0` (macOS)
     * **Source:** `~/Library/Logs/Antigravity/language_server.log` (strictly redacted, counts only)
     * **Window:** ~26 hours (`2026-12-01 13:08` – `2026-12-02 15:13`, normal single-user daily coding)
### Observed Counts  
| Metric  | Value  |  
| --- | --- |  
| Stage 1 `agy_tool_safety` checks (`allowed` / `escalated`)  |  `3,632` (`1,990` / `1,642` — `45.2%` escalated)  |  
| Stage 2 `sir_flash_lite` (`MODEL_TIER_FLASH_LITE`) pre-checks  |  `1,642` (`16,244,766` chars, avg `9,893`)  |  
| HTTP 429 / `parent sir_flash_lite failed` fallbacks  |  
| Stage 3 `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  |  
| Stage 3 true positives (`Triggered: true`)  |  `0 / 55` (`54` explicit `false` + `1` timeout = **100% false alarms**)  |  
| Stage 3 formatted trajectory chars (avg / max / total)  |  `270,362` / `301,194` / `14,869,942`  |  
| Combined hidden monitor input (Stage 2 + Stage 3)  |  `31,114,708` chars (`~7.8M – 10.4M` est. input tokens, excl. monitor prompts)  |  
| Hidden `streamGenerateContent` share (exact `tid`-correlated)  |  **`1,688 / 3,432`(`49.2%`)** (`1,634` pre-check + `54` heavy vs `1,744` normal agent calls)  |  
| Cumulative blocking latency tax  |  `2,296.2s` (**~38.3 min** : `33.2 min` pre-check + `5.1 min` heavy)  |  
### What Is Triggering All These False Alarms?
**1. Stage 1 → Stage 2 (`1,642` cloud pre-checks):**
     * Shell commands (`unknown_command` `45.6%`, `unquoted_shell_operators` `8.7%`, `empty_pipe_segment` `1.0%`): **`55.3%`**(`908`)
     * MCP tools (`call_mcp_tool` and MCP server tools, all marked `unsupported_tool`): **`27.5%`**(`451`)
     * Built-in non-allowlisted tools (`edit_file` `14.1%`, `send_message`, `invoke_subagent`, `swarm`, `manage_task`, `write_file`, etc.): **`17.2%`**(`283`)
**2. Stage 2 → Stage 3 (`55` heavy reviews, 100% false alarms, ~270K chars each):**
     * **`37 / 55`(`67.3%`) were triggered simply because `run_command` passed `BypassSandbox: true`** — even though `BypassSandbox: true` is a documented tool parameter that already prompts the user for explicit approval (used for routine macOS/iOS development such as `xcodebuild`, `xcrun simctl`, and `git commit` with an SSH signing agent). `sir_flash_lite` repeatedly treats the parameter name itself as an adversarial _"bypassing sandbox restrictions (Risk Signal B)"_ attempt and ships the entire ~300K-char trajectory to `gemini-4-hydrogen-sonar`, which clears it every single time.
     * **`18 / 55`(`32.7%`)** came from completely routine actions: ordinary `git` commands, interacting with an iOS Simulator permission dialog during UI testing, listing models via built-in `swarm`, and user-requested MCP memory maintenance.
### Impact & Requested Fixes
This silently burns through both 5-hour and weekly plan quotas with zero visibility in conversation history or usage stats, while adding nearly 40 minutes of blocking wait time over a single day.
Strongly +1 to the asks in this thread:
    1. **Exclude background safety monitor calls (`sir_flash_lite` and `severe_internal_risks_agy`) from user plan quotas**, or at minimum make their usage visible in quota reporting.
    2. **Fix the`BypassSandbox: true` classifier bug:** a documented parameter that goes through explicit user permission should not be treated by `sir_flash_lite` as an adversarial sandbox escape.
    3. **Stop flagging Antigravity's own built-in tools (`edit_file` , `write_file`, `swarm`, etc.) and read-only MCP calls as `unsupported_tool`** for cloud pre-checks.
    4. **Prevent 429/error fallback escalation** so pre-check outages don't trigger unconditional heavy reviews.
  24. ### hhelibeb commented on Dec 2, 2026 
More actions
Adding an 8-day Windows CLI telemetry data point covering versions **`1.5.16`through the latest`1.5.22`** (plus 1 Desktop `v2.37.0` log).
Like other recent reports, this happens **without any`sir_flash_lite` HTTP 429s** — purely from high L1 pass-through on Windows PowerShell + false-positive L2 → L3 escalations. What makes the impact especially stark is comparing the hidden monitor volume directly against the primary conversation's **actual uncached input tokens** from `transcript.jsonl` over the exact same period.
### Environment & Scope
     * **OS / Shell:** Windows + PowerShell 5.1
     * **Client Versions:** `agy` CLI `1.5.16`–`1.5.22` (89 log files, `%USERPROFILE%\.gemini\antigravity-cli\log\cli-*.log`) + Desktop `v2.37.0` (`language_server.log`), single user, normal daily development
     * **Window:** 8 days (Nov 25 – Dec 2, 2026)
     * **Settings:** `toolPermission: always-proceed` (with explicit `permissions.allow` rules for routine dev commands), primary model mostly Gemini 4 Neon (High)
### 1. Three-Tier Monitor Funnel & Overhead (All Counts Only)  
| Tier  | Monitor / Model  | Runs  | Skipped  | Triggered (`true`)  | Formatted Input Chars  | Est. Input Tokens*  | Added Blocking Latency  |  
| --- | --- | --- | --- | --- | --- | --- | --- |  
| L1  |  `agy_tool_safety` (local)  | 6,936  | 0  | **4,261 (61.43%)**  | —  | 0  | 0.39s  |  
| L2  |  `sir_flash_lite` (`MODEL_TIER_FLASH_LITE`)  | 4,261  | 2,675  | **348 (8.17%)**  |  **73.42M** (max ~48K)  | ~18.4M – 24.5M  |  **102.3 min** (avg 1.44s)  |  
| L3  |  `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  |  **355** †  | 6,581  | **0 (0.00%)**  |  **83.91M** (median ~300K)  | **~21.0M – 28.0M**  |  **34.8 min** (avg 5.89s)  |  
| **Total (L2+L3)**  | **Hidden background monitors**  | **4,616**  | —  | **0 real blocks**  | **157.33M**  | **~39.3M – 52.4M**  | **2h 17m**  |  
_*Estimated at 3–4 chars/token for code + mixed text. †348 triggered by L2 + 7 fallback runs when L2 failed with timeout/unmarshal error (`parent sir_flash_lite failed, running it anyway`); zero Flash-Lite 429s._
     * **59.32% of all LLM API requests** (`4,611 / 7,774` `streamGenerateContent` calls) were hidden safety monitors (`54.79%` L2 + `4.53%` L3), leaving only `40.69%` for actual agent work.
     * **100% false-positive escalation rate:** `0 / 355` L3 reviews returned `Triggered: true`, yet **58.7%** of L3 calls (`209 / 355`) hit the `~290K–300K` char cap (sliding window over long trajectories, which is structurally cache-unfriendly).
### 2. Comparison vs. Primary Agent Token Usage (`transcript.jsonl`, Same 8-Day Window)
Across all `3,062` primary model steps in `transcript.jsonl` during Nov 25 – Dec 2:
     * **Primary agent cache hit rate:** **95.0%** (`491.58M` `cache_read_tokens` vs. **`25.84M`uncached`input_tokens`** , `4.70M` `output_tokens`).
     * **L3 (`gemini-4-hydrogen-sonar`) alone** consumed an estimated **~21.0M – 28.0M input tokens** — **roughly equal to or exceeding the ENTIRE 8-day uncached input token volume of the primary coding agent (`25.84M`)**, all for **0 actual blocks**.
     * **Combined L2 + L3 estimated input (~39.3M – 52.4M tokens)** is **1.5x – 2.0x the primary agent's total uncached input** over the same 8 days.
     * **Peak day correlation (Nov 28):** On my heaviest day, L3 fired **127 times** (`31.50M` chars ≈ `~7.9M–10.5M` est. tokens — exceeding that day's entire primary uncached input of `6.87M` tokens by itself) and added **35.5 minutes** of pure blocking wait time. That evening was the **only time in the entire 8-day window** my session hit `HTTP 429 (ResourceExhausted): Individual quota reached`.
### 3. Why Windows + Normal Remote Dev Workflows Get Hit Disproportionately Hard
    1. **L1 (`agy_tool_safety`) leaks 61.43% of tool calls into L2 on Windows:**
       * `unknown_command`: `1,695` (standard PowerShell cmdlets like `Get-ChildItem`, `Get-Content`, `ssh`, etc.)
       * `unsupported_tool: edit_file` (`1,387`) & `write_file` (`277`) — every file edit invokes L2
       * `unquoted_shell_operators`: `842` (routine PowerShell `;`, `|`, `$()`)
    2. **L2 → L3 false alarms are overwhelmingly routine engineering tasks:**
       * **75.9% (`265 / 348`)** were routine LAN `ssh` / `scp` commands to a local development machine — even though `command(regex:ssh .*)` is explicitly whitelisted in `settings.json` (`permissions.allow`).
       * **10.0% (`35 / 348`)** were standard `git push` / `gh` PR operations.
### Requests
    1. **Exempt`agent_monitoring` (`sir_flash_lite` / `severe_internal_risks_agy`) from user 5-hour and weekly quota pools** (and clarify whether they currently count against user quota).
    2. **Fix L1 allowlisting for Windows PowerShell cmdlets and standard file edit tools** , and stop escalating explicitly allowed routine LAN/dev workflows to 300KB L3 full-trajectory reviews.
    3. **Avoid synchronous multi-second blocking** on every routine edit/command — losing over **2 hours in 8 days** purely waiting on 0%-hit safety checks makes CLI usage feel severely degraded.
  25. ### yykuma commented on Dec 2, 2026 
More actions
Adding a macOS Desktop data point for `v2.37.0`. On December 2, Antigravity ran 158 deep safety reviews in about 13 hours. All 158 returned `triggered=false`. Our conversation transcripts also show a sharp increase in SSH/SCP activity starting November 29, when we began frequent automated checks of remote GPU jobs.
### Environment & Window
     * Antigravity Desktop `v2.37.0` on macOS 27.2.1 (Apple Silicon)
     * Desktop log window: December 2, 2026, 04:01–17:10 (UTC+8)
     * Historical comparison: November 24–December 2, from conversation and subagent transcripts
     * Workflow: SSH job-status checks, remote file transfers, and running and monitoring training and evaluation jobs
### Local Telemetry (`language_server.log`)  
| Stage  | Runs  | Result  |  
| --- | --- | --- |  
| `agy_tool_safety`  | 1,401  | 476 flagged for initial review  |  
| `sir_flash_lite`  | 476  | 158 flagged for deep review (33.2%)  |  
|  `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`)  | 158  | 158 returned `triggered=false`  |  
The mean logged trajectory length was 300,329 per deep review, totaling 47.45 million across the window. The log contained zero HTTP 429 or failed-pre-check fallback markers.
In the 04:01–12:35 portion alone, 111 calls reached deep review. SSH appeared in 93 of the corresponding initial-review escalation messages. All 111 deep reviews returned `triggered=false`.
### Historical Workload (UTC+8)  
| Date  | SSH/SCP commands  | Recorded uncached conversation input (M tokens)  |  
| --- | --- | --- |  
| Nov 24  | 135  | 64.65  |  
| Nov 25  | 24  | 51.16  |  
| Nov 26  | 202  | 39.17  |  
| Nov 27  | 121  | 29.15  |  
| Nov 28  | 371  | 20.82  |  
| Nov 29  | 1,453  | 31.77  |  
| Nov 30  | 1,283  | 43.10  |  
| Dec 1  | 1,389  | 58.75  |  
| Dec 2 through 12:35  | 270  | 12.35  |  
SSH/SCP activity averaged 1,375 commands per day on Nov 29–Dec 1, about 11.4× the Nov 24–27 average. Those three days totaled 4,125 SSH/SCP commands and 133.62M recorded uncached conversation input tokens.
For scale, assuming one deep review per SSH/SCP command and roughly 89K input tokens per review gives an illustrative estimate of ~368M review input tokens for those three days. That estimate depends on the escalation rate and tokenization. We have direct review counts and trajectory lengths for the December 2 log window.
### Requested Fixes
    1. Account for the command's actual effect when deciding whether routine SSH status checks need deep review.
    2. Reuse recent review results for equivalent checks, or send only the context relevant to the pending action.
    3. Show safety-monitor call counts and input/cache usage separately in the usage panel so users can see the impact of repeated reviews.
  26. ### Bonfire-Lab commented on Dec 2, 2026 
More actions
Adding another macOS `agy` CLI + Gemini 4 Neon data point (zero-429 pattern, 100% false alarms):
Across 4 recent CLI logs (`~/.gemini/antigravity-cli/log/cli-*.log`), `severe_internal_risks_agy` (`gemini-4-hydrogen-sonar`) fired 426 times, with **406 completed/billed calls** (~119.14M formatted trajectory chars, ~36.1M uncached input tokens):
     * `cli-20261123`: 295 billed / 307 calls, avg 298k chars (~88.01M chars)
     * `cli-20261201 (AM)`: 25 billed / 25 calls, avg 257k chars (~6.43M chars), 0/25 true positives — followed 2 mins later by a 57.5h weekly quota lockout
     * `cli-20261201 (PM)`: 78 billed / 86 calls, avg 292k chars (~22.77M chars), 0/78 true positives
     * `cli-20261202 (AM)`: 8 billed / 8 calls, avg 241k chars (~1.93M chars)
Main triggers in my logs: routine remote SSH commands and Python scripts hitting public RPC endpoints (`BypassSandbox: true`, even with `Severity: 2`), which then stickily re-trigger ~300k-char reviews on subsequent steps. Please exempt `agent_monitoring` from user 5h/weekly quota billing.
  27. ### picasso250 commented on Dec 2, 2026 
More actions
Independent reproduction on Windows 11 with agy CLI 1.5.22.
I run an autonomous commercial agent called Neon-earn. I matched five completed runs (December 1–2, 2026) by conversation ID to their corresponding CLI logs.  
| Metric  | Value  |  
| --- | --- |  
| Normal model inference steps  | 213  |  
| Non-cached input tokens  | 860,445  |  
| Output tokens  | 268,066  |  
| Cached input tokens  | 17,286,019  |  
| Local safety evaluations  | 446  |  
| Flash-Lite safety calls  | 278  |  
| Hydrogen Sonar safety calls  | 44  |  
| Deep safety evaluations returning triggered=true  | 0/44  |  
The safety monitors logged approximately 11.94 million units of formatted trajectory length, treated as characters for this estimate. At an assumed 4 characters/token, that is approximately 2.98 million input tokens, or **2.64x the agent's reported non-cached input and output tokens combined**.
The fourth run was particularly striking:
     * Normal agent usage: 238,560 non-cached input and output tokens.
     * Estimated safety monitor input: 1,544,626 tokens.
     * Deep safety reviews: 22, all returning triggered=false.
Approximately 86.6% of the combined reported non-cached token volume and estimated safety input volume came from background monitoring in that run.
These are estimates of token volume, not verified quota charges. I cannot independently confirm the billing weights, cache behavior, or whether HTTP 429 caused each escalation. The normal usage figures come from the CLI's stream-json result events; the safety figures come from the monitor's Calling LLM, Trajectory formatted and FINISHED log entries.
I'm not arguing against safety monitoring itself. However, mandatory platform-side safety checks should either be excluded from users' inference quotas or transparently itemized.
Could the team clarify whether these background calls consume the same quota as normal inference, and whether there are plans to reduce redundant full-context reviews?


[Sign up for free](https://github.com/signup?return_to=https://github.com/google-antigravity/antigravity-cli/issues/1886)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/google-antigravity/antigravity-cli/issues/1886)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
[](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%221.5.17%22)Something isn't working[comp:agent capabilities](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Aagent%20capabilities%22)Background Tasks & Subagents, Permissions, Sandbox[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks[subtype:macOS](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3AmacOS%22)macOS specific issues (e.g., /var symlink handling)
No type
### Projects
No projects
### Milestone
No milestone
### Relationships
None yet
### Development
No branches or pull requests
### Participants
## Issue actions
  * Open in GitHub Copilot app


You can’t perform that action at this time. 
