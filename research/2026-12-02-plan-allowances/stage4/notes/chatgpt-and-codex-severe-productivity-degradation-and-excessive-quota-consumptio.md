---
title: 'ChatGPT and Codex: severe productivity degradation and excessive quota consumption
  · Issue #63912 · openai/codex'
id: chatgpt-and-codex-severe-productivity-degradation-and-excessive-quota-consumptio
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:23:17.754343Z'
updated: '2026-12-02T16:36:00.846502Z'
source: https://github.com/openai/codex/issues/63912
source_domain: github.com
fetched_at: '2026-12-02T15:23:17.604911Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'GitHub openai/codex #63912 (2026-11-25T13:06Z, user masik19772097-ux, ChatGPT
  Plus, openai/gpt-6.2-sol via OpenCode 2.3.2 OAuth): Russian text states a restore-from-backup
  task took two attempts, 85 model calls, more than three million tokens incl. cache
  and 11% of the five-hour limit. Eligible Part B (Sol/Plus) with flags: third-party
  client, lower-bound tokens, cache included, no window start/end, effort not stated.'
---

[Skip to content](https://github.com/openai/codex/issues/63912#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/63912) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/63912) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/63912) to refresh your session. Dismiss alert
#  ChatGPT and Codex: severe productivity degradation and excessive quota consumption #63912
Copy link
Copy link
Backlog
Backlog
[ChatGPT and Codex: severe productivity degradation and excessive quota consumption](https://github.com/openai/codex/issues/63912#top)#63912
Copy link
Labels
Something isn't working[model-behavior](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22model-behavior%22)Issues related to behaviors exhibited by the model[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Nov 25, 2026](https://github.com/openai/codex/issues/63912#issue-6605159815)
Issue body actions
**ChatGPT и Codex: месяц деградации вместо продуктивной работы**
Я являюсь платным пользователем ChatGPT Plus. Если в повседневных вопросах ChatGPT ещё помогает, то профессиональная работа в связке с Codex за последний месяц стала практически невозможной.
Задания либо не выполняются, либо выполняются вопреки прямым инструкциям. Ассистент предлагает технические решения, не предупреждая об известных рисках и возможных последствиях. В результате приходится тратить оплаченные лимиты на устранение ошибок самого искусственного интеллекта.
Сегодня элементарное поручение по восстановлению уже настроенной системы из готовой резервной копии потребовало двух попыток, 85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита.
По моей оценке, 90–95% ресурсов сейчас расходуется не на развитие моих проектов, а на исправление ошибок, повторение поручений и восстановление ранее работавших функций.
Фактически развитие моих проектов остановилось месяц назад. Даже минимальные изменения становятся причиной новых проблем.
Я неоднократно обращался в поддержку OpenAI. Получаю формальные ответы и запросы дополнительных сведений, но конкретного решения, восстановления лимитов или компенсации до сих пор нет.
При этом ситуация с каждым днём ухудшается.
Я плачу за инструмент, который должен экономить моё время, а вместо этого теряю время, деньги и возможность полноценно работать.
Постоянные признания ошибок со стороны ChatGPT ничего не меняют. Ответственность за последствия этих ошибок фактически полностью перекладывается на пользователя.
Требую полноценного технического расследования, восстановления качества работы Codex и компенсации необоснованно израсходованных лимитов.
Environment: OpenCode 2.3.2, ChatGPT OAuth, openai/gpt-6.2-sol, MCP integration. The observed execution issues occurred in this third-party integration, not a confirmed reproduction in the official Codex CLI.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
[model-behavior](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22model-behavior%22)Issues related to behaviors exhibited by the model
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Nov 25, 2026](https://github.com/openai/codex/issues/63912#event-37254255129)
  2. ### github-actions commented on Nov 25, 2026 
[on Nov 25, 2026](https://github.com/openai/codex/issues/63912#issuecomment-7163314720) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
English translation:
**ChatGPT and Codex: a month of declining performance instead of productive work**
I am a paying ChatGPT Plus subscriber. ChatGPT is still helpful with everyday questions, but using it alongside Codex for professional work has become practically impossible over the past month.
Tasks are either left undone or carried out in direct violation of my instructions. The assistant proposes technical solutions without warning me about known risks or possible consequences. As a result, I have to spend my paid quota fixing mistakes made by the AI itself.
Today, a simple task to restore an already configured system from an existing backup took two attempts, 85 calls to the model, more than three million processed tokens including cached tokens, and 11% of my five-hour quota.
I estimate that 90–95% of my usage now goes toward fixing mistakes, repeating instructions, and restoring features that previously worked, instead of moving my projects forward.
In practice, progress on my projects stopped a month ago. Even the smallest changes cause new problems.
I have contacted OpenAI support several times. I receive boilerplate replies and requests for more information, but I still have no concrete resolution, quota restoration, or compensation.
The situation is getting worse by the day.
I pay for a tool that is supposed to save me time, but instead I am losing time, money, and the ability to do my work properly.
ChatGPT's repeated acknowledgments of its mistakes change nothing. In practice, the user is left to bear full responsibility for the consequences of those mistakes.
I demand a full technical investigation, restoration of Codex's performance, and compensation for the quota consumed without justification.
Environment: OpenCode 2.3.2, ChatGPT OAuth, openai/gpt-6.2-sol, MCP integration. The observed execution issues occurred in this third-party integration, not a confirmed reproduction in the official Codex CLI.
  3. ### github-actions commented on Nov 25, 2026 
[on Nov 25, 2026](https://github.com/openai/codex/issues/63912#issuecomment-7163326518) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [GPT-6.2 Astra and Sol — Behavioral regressions, unreliable execution and excessive human supervision #63466](https://github.com/openai/codex/issues/63466)
_Powered by[Codex Action](https://github.com/openai/codex-action)_


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/63912)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/63912)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Something isn't working[model-behavior](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22model-behavior%22)Issues related to behaviors exhibited by the model[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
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
