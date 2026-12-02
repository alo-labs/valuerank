---
title: '[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in
  1.5.17 vs 1.5.16 · Issue #1890 · google-antigravity/antigravity-cli'
id: bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151
tags:
- plan-allowance-model-evidence-e73309
- antigravity
created: '2026-12-02T15:14:14.399360Z'
updated: '2026-12-02T16:36:00.681948Z'
source: https://github.com/google-antigravity/antigravity-cli/issues/1890
source_domain: github.com
fetched_at: '2026-12-02T15:14:14.261527Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'GitHub issue 1890 (opened 2026-11-26): controlled agy acp runs on Gemini
  4 Neon XHigh pair token counts at API rates ($3/M in, $15/M out) with /usage weekly
  and 5h percentage-point deltas; default agent about $6.00 API-equivalent per weekly
  pp; custom agent 4.00x in 1.5.17, reverted server-side 2026-11-30. Plan tier not
  stated.'
---

*Suggested by [[google-ai-ultra-gemini-models-weekly-quota-drained-to-000-in-3-days-of-normal-ag]] — custom-agent 4x billing issue referenced by forum thread*

*Suggested by [[google-antigravity-quota-reset-2026-5h-weekly-limits]] — cited as primary source for 4x multiplier benchmark*

[Skip to content](https://github.com/google-antigravity/antigravity-cli/issues/1890#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/1890) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/1890) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/1890) to refresh your session. Dismiss alert
#  [Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16
Copy link
Copy link
[[Bug]: agy acp --agent <custom-agent> consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16](https://github.com/google-antigravity/antigravity-cli/issues/1890#top)#1890
Copy link
Labels
[](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%221.5.17%22)Something isn't working[comp:agent capabilities](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Aagent%20capabilities%22)Background Tasks & Subagents, Permissions, Sandbox[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks[comp:customizations](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Acustomizations%22)Plugins & Skills, MCP, Status Line, Window Title[regression issue](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22regression%20issue%22)To spot regression issues from previous updates[subtype:ubuntu/Linux](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3Aubuntu%2FLinux%22)Ubuntu/Linux build, execution, or keybinding issues
## Description
opened [on Nov 26, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#issue-6620444933)
Issue body actions
### Antigravity CLI Version
1.5.17 (regressed vs 1.5.16)
### Environment Context
  * **OS:** Linux x86_64 (Fedora 45)
  * **Shell:** bash
  * **Terminal Emulator:** not applicable (reproduced via headless `agy acp` stdio client)
  * **Runtime Version:** Antigravity CLI 1.5.16 vs 1.5.17 (consumer OAuth plan, Gemini Models)
  * **Hardware Details:** x86_64 desktop, single isolated process per run (no concurrent sessions)


### Steps to Reproduce
**Summary**
Starting in `agy` **1.5.17** , running `agy acp --agent <custom-agent>` consumes **exactly 4.00× Gemini weekly and 5-hour quota per token** compared to **1.5.16** on the exact same custom agent, model, and prompt. On the default agent (`agy acp` without `--agent`), 1.5.16 and 1.5.17 consume the exact same quota per token. Nothing in the 1.5.17 release notes mentions a 4× multiplier for custom agents.
**Minimal reproduction**
  1. Create an empty directory with a `.git/` folder and a minimal custom agent (no tools, minimal 1-line prompt) at `.agents/agents/notools-custom.md`: 

```
---
name: notools-custom
description: Minimal custom agent with no tools
mainAgent: true
subagent: false
tools: []
inheritCustomizations: false
excludeDefaultComponents: true
---
You are a terse assistant. Answer directly.
```

  2. Check baseline quota until two consecutive reads agree: 

```
AGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p "/usage" --output-format json
```

Record `remaining_fraction` for `gemini-weekly` and `gemini-5h` under `Gemini Models`.
  3. Run one turn against `agy acp --agent notools-custom` with `Gemini 4 Neon (XHigh)` using a minimal stdio ACP client (`initialize` → `authenticate` → `session/new` with `mcpServers: []` and no `_meta` → `session/set_model` → `session/prompt`, then exit): 

```
import json, os, subprocess, sys, threading

binary, work, prompt = sys.argv[1], sys.argv[2], sys.argv[3]
extra = sys.argv[4:]  # e.g. ["--agent", "notools-custom"]
proc = subprocess.Popen(
    [binary, "acp", *extra], cwd=work,
    env={**os.environ, "AGY_CLI_DISABLE_AUTO_UPDATE": "1"},
    stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
    text=True, bufsize=1,
)
results, lock, nid = {}, threading.Condition(), [0]

def send(obj):
    proc.stdin.write(json.dumps(obj) + "\n")
    proc.stdin.flush()

def req(method, params):
    nid[0] += 1
    rid = nid[0]
    send({"jsonrpc": "2.0", "id": rid, "method": method, "params": params})
    with lock:
        while rid not in results:
            lock.wait(timeout=300)
        return results.pop(rid)

def reader():
    for line in proc.stdout:
        msg = json.loads(line)
        if "method" in msg and "id" in msg:
            send({"jsonrpc": "2.0", "id": msg["id"], "error": {"code": -32601, "message": "unsupported"}})
        elif "id" in msg:
            with lock:
                results[msg["id"]] = msg
                lock.notify_all()

threading.Thread(target=reader, daemon=True).start()
try:
    init = req("initialize", {"protocolVersion": 1, "clientCapabilities": {"fs": {"readTextFile": False, "writeTextFile": False}, "terminal": False}})
    methods = (init.get("result") or {}).get("authMethods") or []
    if methods:
        req("authenticate", {"methodId": methods[0]["id"]})
    res = req("session/new", {"cwd": work, "mcpServers": []})["result"]
    sid = res["sessionId"]
    pick = next(m["modelId"] for m in res["models"]["availableModels"] if "Neon (XHigh)" in m["name"])
    req("session/set_model", {"sessionId": sid, "modelId": pick})
    req("session/prompt", {"sessionId": sid, "prompt": [{"type": "text", "text": prompt}]})
    print("session:", sid)
finally:
    proc.terminate()
    proc.wait(timeout=10)
```

Prompt used (with a fresh UUID nonce per run to avoid caching): 
> `Nonce <uuid>. List the first 25 prime numbers, give their sum, and state in one sentence why 1 is not prime. Then stop.`
  4. Re-read `AGY_CLI_DISABLE_AUTO_UPDATE=1 agy -p "/usage" --output-format json` until two consecutive reads agree, and compare the quota delta against the token usage recorded in `~/.gemini/antigravity-cli/conversations/<session>.db` (`gen_metadata`).
  5. Repeat step 2–4 with `agy` **1.5.16** vs **1.5.17** , and as a control without `--agent` (default agent).


### Expected Behavior
A custom agent with no tools and a minimal prompt should draw Gemini quota at the same per-token rate in 1.5.17 as in 1.5.16 and as the default agent (~$6.00 API-equivalent per weekly percentage point on Gemini 4 Neon).
### Actual Behavior / Error Screenshots
In 1.5.17, `--agent notools-custom` draws **exactly 4.00×** the Gemini weekly and 5-hour quota per token compared to 1.5.16 and compared to the default agent in 1.5.17.
Normalizing each run by native Neon token usage at API rates ($3/M uncached input, $15/M output; 0 cached tokens on fresh sessions):  
| Run  |  `agy` version  | `agentScript`  |  `streamGenerateContent` calls  | Native Neon tokens (in / out)  | API equiv. ($)  | Weekly Δ (pp)  | 5h Δ (pp)  | $/weekly pp  | Relative burn  |  
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |  
| `agy acp --agent notools-custom`  | 1.5.16  | `true`  | 2  | 740 / 2,441 (2,307 thinking + 134 resp.)  | $0.038835  | 0.006470 pp  | 0.025886 pp  | **$6.0022**  | 1.00×  |  
| `agy acp --agent notools-custom`  | 1.5.17  | `true`  | 2  | 737 / 3,066 (2,924 thinking + 142 resp.)  | $0.048201  | 0.032133 pp  | 0.128532 pp  | **$1.5001**  | **4.001×**  |  
|  `agy acp` (default agent, run 1)  | 1.5.16  | `false`  | 2  | 12,007 / 2,868  | $0.079041  | 0.013173 pp  | 0.052696 pp  | **$6.0004**  | 1.00×  |  
|  `agy acp` (default agent, run 2)  | 1.5.16  | `false`  | 2  | 12,009 / 2,741  | $0.077142  | 0.012857 pp  | 0.051421 pp  | **$6.0001**  | 1.00×  |  
|  `agy acp` (default agent, run 1)  | 1.5.17  | `false`  | 2  | 12,001 / 3,317  | $0.085758  | 0.014293 pp  | 0.057173 pp  | **$5.9999**  | 1.00×  |  
|  `agy acp` (default agent, run 2)  | 1.5.17  | `false`  | 2  | 12,003 / 3,014  | $0.081219  | 0.013536 pp  | 0.054145 pp  | **$6.0001**  | 1.00×  |  
Notes:
  * This is unrelated to [[Bug]: agy CLI: when the background safety pre-check hits HTTP 429, every tool call is re-reviewed by a larger model and silently drains the plan's 5-hour and weekly quota (about 2.6x normal burn rate) #1886](https://github.com/google-antigravity/antigravity-cli/issues/1886) (safety monitor 429 escalation) and [[Bug]: agy acp 1.5.17 resumes another live process's conversation at startup, and a new session can get that conversation's MCP server #1872](https://github.com/google-antigravity/antigravity-cli/issues/1872)/[[Bug]: 1.5.17 print-mode / concurrent CLI startup auto-resumes live conversations (server.go:5311), causing exponential fork-bomb and runaway spend #1884](https://github.com/google-antigravity/antigravity-cli/issues/1884) (startup conversation resume): every run used zero tools, made zero safety-monitor calls, logged zero 429s and zero conversation resumes, and made exactly 2 `streamGenerateContent` calls (title generation + main turn).
  * Is this 4× quota weighting for custom agents an unintended regression in 1.5.17, or an intentional (currently undocumented) change?


### Logs & Configurations
Relevant lines from `~/.gemini/antigravity-cli/log/acp-server-*.log` for the two `--agent notools-custom` runs:
**1.5.16:**

```
Language server version: 1.5.16
Creating new cascade trajectory (agentScript=true)
# Exactly 2 streamGenerateContent calls in the log; 0 monitor calls; 0 resumes.

```

**1.5.17:**

```
Language server version: 1.5.17
Creating new cascade trajectory (agentScript=true)
# Exactly 2 streamGenerateContent calls in the log; 0 monitor calls; 0 resumes.

```

Agent file (`.agents/agents/notools-custom.md`):

```
---
name: notools-custom
description: Minimal custom agent with no tools
mainAgent: true
subagent: false
tools: []
inheritCustomizations: false
excludeDefaultComponents: true
---
You are a terse assistant. Answer directly.
```

👍React with 👍62Reacted by Brian Grablin, Frank Vitale, sywd1118, sssysy, Lasse Räty, mary, Ievgen Pyrogov, Matias Iseas, Stanisław Pitucha, Erol Ozcan and 52 more
👀React with 👀12Reacted by Frank Denis, Abraham Ingersoll, Ibrahim Al-Alali, el-schneider, Emiliyan Vasilev, Certeza, 超级驼鹿, Aleksandr Ippatev, Merlin, Yuta110972 and 2 more
## Activity
  1. [manirajc](https://github.com/manirajc)
added 
Something isn't working
[subtype:ubuntu/Linux](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3Aubuntu%2FLinux%22)Ubuntu/Linux build, execution, or keybinding issues
[comp:agent capabilities](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Aagent%20capabilities%22)Background Tasks & Subagents, Permissions, Sandbox
[comp:customizations](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Acustomizations%22)Plugins & Skills, MCP, Status Line, Window Title
[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks
[regression issue](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22regression%20issue%22)To spot regression issues from previous updates
[on Nov 26, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37336229972)
  2. ### lolmatikx commented on Nov 26, 2026 
More actions
Experiencing this too. 5-hour Usage limits drained in 45 minutes Vs 4-5 hours before.
👍React with 👍8Reacted by Erol Ozcan, Mateo Lafalce, Abraham Ingersoll, Vadim Kuznetsov, Lucas Schwalm Silva, Yachin76, 超级驼鹿 and yacine694
  3. ### Pgooone commented on Nov 27, 2026 
More actions
Experiencing this too. 5-hour Usage limits drained in 10 minutes Vs 4-5 hours before.
👍React with 👍6Reacted by Aleksandar Puharic [Rolfs], Yixuan, Abraham Ingersoll, sltc-huangzhenyu (Hu Fan (Ko)), Yachin76 and yacine694
  4. ### uni1k commented on Nov 27, 2026 
More actions
我是使用了一个完整的五小时配额，然后周配额也清空了，我记得在五小时配额使用之前当时周配额还有一半以上的。
👍React with 👍9Reacted by Yixuan, kaku717813694, Lunar Dev, uni1k, z121245017-ai, Theo_1893, Yachin76, eden and Allen Zhang
  5. ### EricGao-Byte commented on Nov 27, 2026 
More actions
Experiencing this too。
  6. ### dbrenzis commented on Nov 27, 2026 
More actions
  7. ### yaoshengzhe commented on Nov 27, 2026 
Collaborator
More actions
This is intentional, not a regression. Conversations run by a custom agent (`.agents/agents/*`, plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent. The default agent and built-in agents are unchanged.
For the standard rate, run without `--agent` and put your instructions in rules (`AGENTS.md`/`GEMINI.md`) or skills.
👍React with 👍1Reacted by yiruxiao262
👎React with 👎613Reacted by Aleksandar Puharic, Luna, qvsix, lolmatikx, juziguai, wsw3939, xiaoyiru92-cmd, shinkimea, many bear, tsukumi and 603 more
😄React with 😄9Reacted by Emilia296, Dolutech, IA20201, yiruxiao262, Human, Aurélien Rouëné, Ahmet, Xav1erSue and ang_yang
🎉React with 🎉2Reacted by yiruxiao262 and Hen Greville
😕React with 😕13Reacted by Si1entroom, yiruxiao262, safwan6363, Matias Iseas, Human, Bill Hedworth, Thomas, David Marcos, leocura, Lewin Kelly and 3 more
❤️React with ❤️1Reacted by yiruxiao262
🚀React with 🚀2Reacted by yiruxiao262 and Stephan Beal
👀React with 👀6Reacted by SourceCodeplz, Fabison Andrea de Souza, zuiailaoda, Matt, Mateo Lafalce and yiruxiao262
  8. [yaoshengzhe](https://github.com/yaoshengzhe)
closed this as [completed](https://github.com/google-antigravity/antigravity-cli/issues?q=is%3Aissue%20state%3Aclosed%20archived%3Afalse%20reason%3Acompleted)[on Nov 27, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37511182406)
  9. ###  46 remaining items
Load more
  10. ### anxkhn commented on Nov 29, 2026 
Last edited by anxkhn
More actions
i wrote an open letter to google covering this issue along with the gemini cli shutdown and the third-party rules. the ask on this one is simple: announce quota changes in the release notes before they bill people. letter with sources: <https://labs.anaskhan.me/open-letter/> (video thread: <https://x.com/AnxKhn/status/2127112418094641219>)
  11. ### MetcalfSolutions commented on Nov 29, 2026 
Last edited by MetcalfSolutions
More actions
Seeing the same issue on 1.5.17, and it's a serious step in the wrong direction. One carbon and four hydrogens make methane. That's fitting, because this 4× quota burn stinks of it.
Charging 4× quota for third-party tools or external harnesses is one thing, assuming it's actually announced. Silently burning 4× quota just for running a named agent inside the native harness is hard to justify, and slipping it into a minor release without a single mention in the changelog is worse. That's core, first-party functionality getting penalized out of nowhere.
Can the team give a straight answer on whether this agentScript=true weighting is a bug or an intentional change? If it's intentional, why is native --agent functionality being charged 4×?
👍React with 👍11Reacted by Akshay Budhiraja, thisiskicker, Nikita Ladyzhnikov, Dany M, biscober, Lucas Schwalm Silva, Xav1erSue, Jason Axelson, Daniel Omusula, Alper TÖR and 1 more
  12. [MrAres259](https://github.com/MrAres259)
added a commit that references this issue [on Nov 29, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37629994641)
[Olas con el agente por defecto: los agentes personalizados cuestan ~4…](https://github.com/MrAres259/gemini-subagents/commit/3cd7658b5a62a366de1962372b0ae3dd579014c4)
  13. ### Eneasf commented on Nov 29, 2026 
More actions
Same here. Quota burned without any notice...
  14. ### epiphanizer commented on Nov 29, 2026 
More actions
> This is intentional, not a regression. Conversations run by a custom agent (`.agents/agents/*`, plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent. The default agent and built-in agents are unchanged.
> For the standard rate, run without `--agent` and put your instructions in rules (`AGENTS.md`/`GEMINI.md`) or skills.
You guys are getting ratioed, and deserve it.
🚀React with 🚀8Reacted by Dany M, biscober, BeyondToBe, Lucas Schwalm Silva, Kvxin, Theo_1893, 김윤우 and yacine694
  15. ### LeoNatan commented on Nov 30, 2026 
More actions
Yall be careful not to get your entire Google accounts banned for having opinions! 🤣
😄React with 😄22Reacted by Nightchamp, Taki, Theo_1893, Yuto Nakamura, sbs818, nuuritas, tsukumi, Nandana Prabaswara, xrh0905, canxin and 12 more
  16. [wsauret](https://github.com/wsauret)
added a commit that references this issue [on Nov 30, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37651631219)
[chore(antigravity): refuse agy 1.5.17 and later as a bump candidate](https://github.com/wsauret/flywheel/commit/8587c51e1db1ba0f0c32bf038de99183f122e601)
  17. ### leandrob13 commented on Nov 30, 2026 
More actions
What about if we want to use bots in ORCA:
The grey area to watch (systemPrompt.append / agentScript=true) In [google-antigravity/antigravity-cli#1890](https://github.com/google-antigravity/antigravity-cli/issues/1890), maintainer [@yaoshengzhe](https://github.com/yaoshengzhe) confirmed the higher custom-agent quota burn is intentional:
"Conversations run by a custom agent (.agents/agents/*, plugin agents, and their subagents) are billed as custom-agent requests, which draw quota at a higher rate than the default agent... For the standard rate, run without --agent and put your instructions in rules ([AGENTS.md](https://github.com/google-antigravity/antigravity-cli/issues/1890#orca-native-chat-file=AGENTS.md)/GEMINI.md) or skills."
In that issue's reproduction table, the 4× custom-agent runs logged agentScript=true, while the 1× default agy acp runs logged agentScript=false.
Looking at your local ACP server logs for this session:
In [acp-server-20261129_222807-99220.log](https://github.com/google-antigravity/antigravity-cli/issues/1890#orca-native-chat-file=%2FUsers%2Fleandrob13%2F.gemini%2Fantigravity-cli%2Flog%2Facp-server-20261129_222807-99220.log%3A4), agy acp advertises _meta.antigravity.systemPrompt.append: true (which Orca uses to append bot context like [SOUL.md](https://github.com/google-antigravity/antigravity-cli/issues/1890#orca-native-chat-file=SOUL.md), [MEMORY.md](https://github.com/google-antigravity/antigravity-cli/issues/1890#orca-native-chat-file=MEMORY.md), and Orca rules/tools). At trajectory creation in [acp-server-20261129_222807-99220.log](https://github.com/google-antigravity/antigravity-cli/issues/1890#orca-native-chat-file=%2FUsers%2Fleandrob13%2F.gemini%2Fantigravity-cli%2Flog%2Facp-server-20261129_222807-99220.log%3A78), this session logged: Creating new cascade trajectory (agentScript=true) By comparison, a bare agy acp session without an appended prompt in [acp-server-20261129_222750-97118.log](https://github.com/google-antigravity/antigravity-cli/issues/1890#orca-native-chat-file=%2FUsers%2Fleandrob13%2F.gemini%2Fantigravity-cli%2Flog%2Facp-server-20261129_222750-97118.log%3A80) logged agentScript=false. What isn't confirmed: Neither the logs nor [#1890](https://github.com/google-antigravity/antigravity-cli/issues/1890) confirm whether agentScript=true triggered by ACP systemPrompt.append (without --agent) receives the 4× backend multiplier or the standard 1× default rate.
  18. ### yaoshengzhe commented on Nov 30, 2026 
Collaborator
More actions
Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.
👍React with 👍52Reacted by Xav1erSue, xrh0905, canxin, Sy03, BiggerdreamStudioDavid, Alper TÖR, Viktor Penelski, Improb, NoRainCity, Soichi Sumi and 42 more
😄React with 😄1Reacted by yiruxiao262
🎉React with 🎉7Reacted by Certeza, safwan6363, Improb, MrAres259, Ryan, Kennedy Wee and Minidoracat
🚀React with 🚀7Reacted by Stephan Beal, safwan6363, Improb, Sébastien Kéroack, MrAres259, Kennedy Wee and Minidoracat
  19. ### erikdemarco commented on Nov 30, 2026 
More actions
> Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.
This explains why this past few days gemini response in ultra subscription feels so fast. Now it will be slow again. I will stop my sub
👎React with 👎4Reacted by reuben77, tiaot33, Chris Toph and shellawa
  20. ### canxin121 commented on Nov 30, 2026 
Last edited by canxin121
More actions
> Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.
Could you check [#1886](https://github.com/google-antigravity/antigravity-cli/issues/1886)? I think this is the most serious and significant problem that `agy` currently has.
We understand that `agy_tool_safety` → `sir_flash_lite` → `severe_internal_risks_agy` is platform-level cyber-abuse / severe-risk monitoring (separate from user tool-approval permissions and `auto_run_safety_gate`, which `--dangerously-skip-permissions` disables). However, both **Anthropic** (server-side Constitutional Classifiers++ / probes) and **OpenAI** (server-side Responses API moderation & `safety_buffering`) run mandatory platform safeguards **inside the server-side inference pipeline** —with minimal latency overhead, zero extra client-side RPCs, and zero hidden deductions from users' personal subscription quotas.
By contrast, **Antigravity** runs mandatory `experimental_only` monitors as **synchronous, blocking client-side`streamGenerateContent` calls** billed directly to users' 5-hour/weekly quotas (hidden from `/usage`), making normal sessions both drastically slower and far more expensive:
    1. **The client already tags`requestType: "agent_monitoring"` , yet the backend bills user quota**: Just like this server-side revert, exempting `requestType == "agent_monitoring"` from users' 5h/weekly quotas and personal 429 buckets (also fixing `#1660`) can be done server-side immediately without waiting for a client update.
    2. **Severe blocking latency + uncached 300K Stage 3 amplification** : `agy_tool_safety` flags routine `edit_file`/`write_file`, orchestration tools, shell pipelines, and 100% of MCP tools as `unsupported_tool`/unsafe, funneling 40%–60% of tool calls into **serialized** cloud Stage 2 checks (~1.5–8s each, turning batched parallel tool turns into tens of seconds of waiting, cf. `#1823`). Any Stage 2 failure (429/5xx/timeout/cancel, due to missing `skip_on_parent_failure`) or sticky false positive (~99.9–100% `triggered=false`) then blocks another ~5–10s in Stage 3 (`gemini-4-hydrogen-sonar`) while resending ~300K chars of **uncached** trajectory (ignoring compaction)—often burning more quota and wall time than the actual work.
👍React with 👍10Reacted by Paul Grandperrin, canxin, biscober, jin2lv, Shelvi Alferez, sbs818, Mr-Cong, Jakub Molinski, yiruxiao262 and Minervaowl7
👎React with 👎4Reacted by canxin, Neodon, Mohammad Shamma and egorlepa
😕React with 😕4Reacted by canxin, jin2lv, Neodon and KardRi
  21. [xian0x5a](https://github.com/xian0x5a)
added a commit that references this issue [on Nov 30, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37667985282)
[chore(antigravity): drop GEMINI.md after Google reverted 4x custom-ag…](https://github.com/xian0x5a/dotfiles/commit/f167ef10342ea6d7af356b4ad9c06db1689c43fe)
Verified[f167ef1](https://github.com/xian0x5a/dotfiles/commit/f167ef10342ea6d7af356b4ad9c06db1689c43fe)
  22. [benank](https://github.com/benank)
added a commit that references this issue [on Nov 30, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37726648293)
[docs(antigravity): note why the ACP spawn never passes --agent](https://github.com/benank/ankielcode/commit/e7bc1d68a609f2cb8eb9eb7796dcda243db27919)
  23. ### stai-code commented on Dec 1, 2026 
More actions
+1 on this. Thanks for rolling back the 4x multiplier, but my weekly quota on Desktop IDE (v44.9.1) was already heavily drained during Nov 26–30 before the hotfix landed (608.28M tokens / 3,137 requests recorded in that window even at a 91.2% cache hit rate).
I've submitted In-App Feedback with diagnostic logs. Please consider issuing a retroactive quota reset/refund for accounts impacted during Nov 26–30!
👍React with 👍1Reacted by glan1992
  24. [yusing](https://github.com/yusing)
added a commit that references this issue [on Dec 2, 2026](https://github.com/google-antigravity/antigravity-cli/issues/1890#event-37914687008)
[revert(agy): restore native custom subagents](https://github.com/yusing/agentic-dotfiles/commit/78fce296821a6f016c551d17c36e6f1e2de869bd)
Verified[78fce29](https://github.com/yusing/agentic-dotfiles/commit/78fce296821a6f016c551d17c36e6f1e2de869bd)


[Sign up for free](https://github.com/signup?return_to=https://github.com/google-antigravity/antigravity-cli/issues/1890)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/google-antigravity/antigravity-cli/issues/1890)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
[](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%221.5.17%22)Something isn't working[comp:agent capabilities](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Aagent%20capabilities%22)Background Tasks & Subagents, Permissions, Sandbox[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks[comp:customizations](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Acustomizations%22)Plugins & Skills, MCP, Status Line, Window Title[regression issue](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22regression%20issue%22)To spot regression issues from previous updates[subtype:ubuntu/Linux](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3Aubuntu%2FLinux%22)Ubuntu/Linux build, execution, or keybinding issues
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
