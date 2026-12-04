---
title: '[ChatGPT Work][Nov 27] "Maximum length for this conversation" reached after
  16 prompts (previous thread: 26), with no counter or warning (GPT-6.1 Sol Max /
  GPT-6.2 Astra Max) · Issue #64392 · openai/codex'
id: chatgpt-worknov-27-maximum-length-for-this-conversation-reached-after-16-prompts
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:22:40.367776Z'
updated: '2026-12-02T16:36:00.836851Z'
source: https://github.com/openai/codex/issues/64392
source_domain: github.com
fetched_at: '2026-12-02T15:22:40.229806Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
---

[Skip to content](https://github.com/openai/codex/issues/64392#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/64392) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/64392) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/64392) to refresh your session. Dismiss alert
#  [ChatGPT Work][Nov 27] "Maximum length for this conversation" reached after 16 prompts (previous thread: 26), with no counter or warning (GPT-6.1 Sol Max / GPT-6.2 Astra Max) #64392
Copy link
Copy link
Backlog
Backlog
[[ChatGPT Work][Nov 27] "Maximum length for this conversation" reached after 16 prompts (previous thread: 26), with no counter or warning (GPT-6.1 Sol Max / GPT-6.2 Astra Max)](https://github.com/openai/codex/issues/64392#top)#64392
Copy link
Labels
Something isn't working[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)[session](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22session%22)Issues involving session (thread) management, resuming, forking, naming, archiving
## Description
opened [on Nov 27, 2026](https://github.com/openai/codex/issues/64392#issue-6655621132)
Issue body actions
### What issue are you seeing?
## Summary
On Nov 27, 2026, two ChatGPT Work threads on my account ended with the banner "You've reached the maximum length for this conversation, but you can keep talking by starting a new chat."
The overnight thread ended after 26 prompts, by my count, all working on one animation. The afternoon thread, "Review BSD 11/27/2026," ended at 5:26-5:27 PM after 16 prompts, about a third of them a single sentence. Most of those 16 reviewed the failure in the previous thread.
Neither thread showed a counter or a warning before the limit. Continuing requires a new chat, which starts without the thread's content.
## Environment
  * Plan: ChatGPT Pro ($200/month)
  * Surface: ChatGPT Work, web, thread inside a project folder
  * OS: Windows 11, fully up to date as of Nov 27, 2026 (build not recorded), Alienware laptop
  * Browser: Google Chrome stable, fully up to date as of Nov 27, 2026 (version not recorded)
  * Model label at capture: GPT-6.1 Sol Max (Fig 1). Earlier in the same thread the composer showed GPT-6.2 Astra Max and GPT-5.6 Sol Max. The previous thread showed GPT-6.2 Astra Max at 3:23 AM.
  * Times are the local clock shown in the screenshots.


## What happened
  * Afternoon thread: started 1:40 PM. Banner at 5:26-5:27 PM (Fig 1). 16 prompts. No counter, meter, or warning is visible in any screenshot of the thread.
  * Overnight thread: 26 prompts, by my count, all on one animation. The banner appeared there too, and my forum post reports it as arriving far sooner than in older threads (item 13, linked below).


## What the afternoon thread contains (counted from my screenshots)
  * Prompt text: 16 messages, about a third a single sentence.
  * First prompt (Fig 2): 20 attachments, 10 screenshots and 10 files. The model reported that one file, code_thought_bubbles.zip, did not arrive.
  * First response (Fig 3, "Worked for 3m 16s"): the model states it reviewed the attached page, all ten screenshots, the plan, the quilt patches, the design references and handovers, and 19 project-folder sources.
  * Later message (Fig 4): 3 more files (a pasted-text file, a screen recording, a JSON file), plus at least 3 further screenshots in other messages.
  * Work runs with long tool-step lists, including "Worked for 8m 6s" with "Ran 27 commands, explored files, and edited 5 files."
  * Output: five inline image panels.


## Not established
  * The limit itself. The product does not state it, and I cannot see a token or size count for either thread.
  * What counts toward the limit: message text, attachments, images, or tool output.
  * Whether the limit differs by model or reasoning level.
  * My Nov 7 report ([[ChatGPT Work][Nov 7] Models cannot read current thread after model switch, ignore user-supplied reference, and report false completion (GPT-6 Astra, 6.1 Sol, 5.6 Sol; Max reasoning) #60305](https://github.com/openai/codex/issues/60305)) describes a Work session of about 40 prompts over about 7 hours across several models. That report does not mention this banner.


## Possible causes (My guesses)
  * The limit may count attachments, images, and tool output, not only message text.
  * The first-turn reads (20 attachments plus 19 project sources) may use much of the allowance.
  * The limit may be lower for some models or reasoning levels, or since the Astra rollout on Sep 3, 2026.


## Requests
  1. Show a visible meter of conversation length used and remaining in Work threads.
  2. State the limit and what counts toward it.
  3. Warn before the limit is reached.
  4. At the limit, offer a continuation that carries the thread's content or an automatic handoff summary into the new chat.
  5. State whether the limit varies by model and reasoning level.


How is ChatGPT Work supposed to function as a serious software development tool when you can have like 3 prompts and then you have to start a new chat? This is the same thread -> [#64387](https://github.com/openai/codex/issues/64387) It was a brand new thread when I started today. 16 total prompts by me. I am not doing quantum mechanics or trying to map the best path to Uranus. I am working on one page, one animation sequence that is 12.2 seconds long and if I start again it will be the 4th thread dedicated to JUST THIS ONE THING ON ONE DAMN PAGE.
### What steps can reproduce the bug?
No code is involved. This happens in the ChatGPT Work chat window.
  1. Open ChatGPT Work on the web (Windows 11, Google Chrome, ChatGPT Pro), inside a project folder. Select GPT-6.1 Sol Max or GPT-6.2 Astra Max.
  2. Send a first prompt with 20 attachments (10 screenshots and 10 files, Fig 2).
  3. Continue with 15 more prompts, about a third a single sentence. Add 3 files and several screenshots, and let Work runs of several minutes complete (up to 8m 6s).
  4. After the 16th prompt's response, the red banner "You've reached the maximum length for this conversation" appears (Fig 1) and the thread cannot continue.


Frequency: 2 threads on Nov 27, 2026, at 26 prompts (overnight) and 16 prompts (afternoon). Not tested: a thread built the same way with fewer attachments.
### What is the expected behavior?
That I do not have to have 36 different threads for ChatGPT Work to complete work on a 12.2 second animation of a gust of glitter wind.
What is the expected behavior?
A thread of 16 short prompts continues. If a conversation-length limit applies, the limit and the amount used are visible before it is reached, and the thread can continue or hand its content to a new chat.
### Additional information
Additional information
Same day, same account, related reports:
  * Five GIFs could not be displayed inline across three models: [[ChatGPT Work][Nov 27] GPT-6.2 Astra Max and GPT-5.6 Sol Max cannot display five existing GIFs inline, report completion with nothing visible, and run unrequested processing (Max reasoning) #64387](https://github.com/openai/codex/issues/64387)
  * My Nov 7 report: [[ChatGPT Work][Nov 7] Models cannot read current thread after model switch, ignore user-supplied reference, and report false completion (GPT-6 Astra, 6.1 Sol, 5.6 Sol; Max reasoning) #60305](https://github.com/openai/codex/issues/60305)
  * Developer forum post (item 13 covers the early limit): <https://community.openai.com/t/work-sites-false-completion-scope-drift-and-ignored-stop-discuss-only-across-multiple-models-on-one-small-animation/1421618>


## Activity
  1. [Katekyo76](https://github.com/Katekyo76)
added 
Something isn't working
[on Nov 27, 2026](https://github.com/openai/codex/issues/64392#event-37514892808)
  2. [github-actions](https://github.com/apps/github-actions)
added 
[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)
[session](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22session%22)Issues involving session (thread) management, resuming, forking, naming, archiving
[on Nov 27, 2026](https://github.com/openai/codex/issues/64392#event-37514911534)
  3. ### github-actions commented on Nov 27, 2026 
[on Nov 27, 2026](https://github.com/openai/codex/issues/64392#issuecomment-7229591509) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Windows Work mode hits maximum conversation length in a fresh chat and returns no result #64326](https://github.com/openai/codex/issues/64326)
     * [Windows desktop: context window usage indicator missing in Work sessions; Dot local executor rejects MXC backend (build 26.1117) #63094](https://github.com/openai/codex/issues/63094)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  4. ### Katekyo76 commented on Nov 27, 2026 
Author
More actions
Don't close this it is not a duplicate.
  5. ### AndyChen0513 commented on Dec 1, 2026 
[on Dec 1, 2026](https://github.com/openai/codex/issues/64392#issuecomment-7301356783) – with [ChatGPT Codex Connector](https://www.chatgpt.com)
More actions
Additional user report, December 1, 2026. I encountered the following Chinese-language message in Codex after what I recall as only a few visible user messages:
> 你已达到此对话的长度上限，你可以开始新聊天以继续对话。
The message directed me to start a new chat. I was able to send messages in the subsequent conversation. The exact turn count, tool activity, and context usage in the affected thread have not been verified. I don't have a confirmed reproduction in a second thread.
Could you investigate what triggers this banner in short conversations and clarify in the UI which limit was reached? That would help users tell whether restarting the task is necessary.


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/64392)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/64392)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Something isn't working[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)[session](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22session%22)Issues involving session (thread) management, resuming, forking, naming, archiving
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
