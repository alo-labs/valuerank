---
title: 'GPT-6.2 Sol uses too much of the usage limit for simple Git operations · Issue
  #64580 · openai/codex'
id: gpt-62-sol-uses-too-much-of-the-usage-limit-for-simple-git-operations-issue-6458
tags:
- plan-allowance-model-evidence-e73309
- part-b-report
created: '2026-12-02T15:11:05.348050Z'
updated: '2026-12-02T16:36:00.454894Z'
source: https://github.com/openai/codex/issues/64580
source_domain: github.com
fetched_at: '2026-12-02T15:11:05.123706Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'Plus user (aungaung99, 2026-11-29, Codex Desktop 26.1120.6357.0, GPT-6.2
  Sol Medium, no Fast): 17-second git status task moved 5h meter 100% to 98%, weekly
  stayed 16%; session log 68,155 input (47,872 cached), 313 output, 68,468 total tokens.
  Eligible Part B row. Page not archivable (proxy 403).'
---

*Suggested by [[usage-is-disappearing-in-5-min-issue-65233-openaicodex]] — duplicate: GPT-6.2 Sol simple git ops usage*

[Skip to content](https://github.com/openai/codex/issues/64580#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/64580) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/64580) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/64580) to refresh your session. Dismiss alert
#  GPT-6.2 Sol uses too much of the usage limit for simple Git operations #64580
Copy link
Copy link
Backlog
Backlog
[GPT-6.2 Sol uses too much of the usage limit for simple Git operations](https://github.com/openai/codex/issues/64580#top)#64580
Copy link
Labels
Issues related to the Codex desktop appSomething isn't working[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Nov 29, 2026](https://github.com/openai/codex/issues/64580#issue-6678753372)
Issue body actions
### What version of the Codex App are you using (From “About Codex” dialog)?
26.1120.6357.0
### What subscription do you have?
ChatGPT Plus
### What platform is your computer?
Microsoft Windows NT 10.0.26320.0 x64
### What issue are you seeing?
I've been using Codex for my daily development work, but since GPT-6.2 Sol came out, my usage limit seems to run out much faster than before.
I haven't done much coding this week, yet my weekly limit is already down to 16%. I don't use Fast Mode, and I mostly use Medium reasoning.
Today I tried a simple test in a new session with GPT-6.2 Sol (Medium).
This was my prompt:
> Run git status --short and git diff --stat only. Summarize the changes briefly. Do not scan other files, spawn subagents, or modify anything.
The task took only 17 seconds.
**Before:**
  * 5-hour limit: 100%
  * Weekly limit: 16%


**After:**
  * 5-hour limit: 98%
  * Weekly limit: 16%


That's a 2 percentage point drop in the displayed 5-hour limit just for running two Git commands and summarizing their output.
I've also noticed high usage when asking Codex to commit changes, push branches, or create pull requests.
I understand that usage depends on context and token consumption, but this feels excessive for such basic tasks.
I'm not sure if this is a bug or expected behavior after the recent usage accounting changes.
I've been relying more on Google Antigravity lately because my Codex allowance is no longer enough for my daily work.
I really like using Codex, but the current usage consumption is making it difficult to use as my primary coding tool.
Could someone look into this?
I've attached screenshots showing my usage before and after the test.
### What steps can reproduce the bug?
  1. Open Codex Desktop on Windows 11.
  2. Start a new session in an existing Git repository.
  3. Select GPT-6.2 Sol with Medium reasoning. Fast Mode is disabled.
  4. Check the usage limits before running anything.
  5. Send this prompt:
> Run git status --short and git diff --stat only. Summarize the changes briefly. Do not scan other files, spawn subagents, or modify anything.
  6. Check the usage limits again after the task completes.


The task took 17 seconds and only ran these two commands:

```
git status --short
git diff --stat

```

**Usage before and after:**
  * 5-hour limit: 100% → 98%
  * Weekly limit: 16% → 16%
  * Credits: 0


I also checked the local session log and found the following token usage:

```
Input tokens:           68,155
Cached input tokens:    47,872
Uncached input tokens:  20,283
Output tokens:             313
Reasoning output tokens:     0
Total tokens:           68,468
Model context window:  475,000
Token usage events:          2

```

The first recorded usage, derived from the cumulative and last usage values, already accounted for 32,699 input tokens.
The last recorded input was 35,456 tokens, roughly 7.46% of the reported context window capacity. Actual context window occupancy was not recorded.
I also noticed a difference between the usage displayed in the app and the local session log. The app showed 98% remaining, while the last rate limit event reported 1% used. I'm not sure whether this is due to rounding or update timing.
**Session ID:**

```
01a2273c-bea8-7f00-b771-8825220807ba

```

The session ID was verified against the original prompt in the local JSONL log.
I don't understand why such a simple task needs to process nearly 68,000 input tokens. Is this amount of context overhead expected?
I've been seeing similar usage consumption with routine commit, push, and pull request operations.
Before-and-after screenshots are attached.
### What is the expected behavior?
_No response_
### Additional information
## Activity
  1. [aungaung99](https://github.com/aungaung99)
added 
Issues related to the Codex desktop app
[on Nov 29, 2026](https://github.com/openai/codex/issues/64580#event-37610020628)
  2. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)
[on Nov 29, 2026](https://github.com/openai/codex/issues/64580#event-37610043073)
  3. ### github-actions commented on Nov 29, 2026 
[on Nov 29, 2026](https://github.com/openai/codex/issues/64580#issuecomment-7255913393) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Codex: Rapid quota exhaustion, local session log timestamps, and lack of control over automatic credit spending #64301](https://github.com/openai/codex/issues/64301)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  4. ### mark-iap commented on Nov 30, 2026 
More actions
I can't tell from the outside whether that specific 2-point drop is a bug, but official docs do explain why a "simple" turn can still use a noticeable amount of a Plus allowance.
On Plus, Work and Codex share a five-hour window and a weekly window; you need remaining usage in both. There is no fixed message count. The published Plus estimate for GPT-6.2 Sol is 17–180 local messages per five-hour window — a range, not a guarantee — and it varies with the task. Prompt length alone is not a reliable estimate: model choice, context, reasoning, tool use, retrieval, and caching all affect usage.
The 68,155 input tokens in your session log (including 47,872 cached) are consistent with the model seeing a large amount of context, not just the two git commands. Official tips for making the allowance last longer include: keep prompts tight, limit source material to the files you actually need, reduce a large AGENTS.md (you can nest them so less is injected), and disable MCP servers you are not using — each one adds context and uses more of the limit. For routine git status or commit work, a smaller or faster model (the docs mention Luna or Terra for everyday or focused tasks), or a lower reasoning level, can use less of the allowance. Lower effort does not always mean a worse result.
Check remaining usage and reset times in Settings → Usage, or with `/status` in the Codex CLI. If the usage still looks wrong after that, OpenAI's guidance is to contact Support with the app, plan, model, reasoning level, timestamps, and the session details you already collected.
Sources (checked 30 November 2026):
     * <https://developers.openai.com/codex/pricing>
     * <https://help.openai.com/en/articles/20001516>
     * <https://help.openai.com/en/articles/11369540>


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/64580)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/64580)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex desktop appSomething isn't working[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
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
