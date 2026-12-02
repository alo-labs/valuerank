---
title: Managing usage with GPT-6 Astra in Work and Codex | OpenAI Help Center
id: managing-usage-with-gpt-6-astra-in-work-and-codex-openai-help-center
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:08.378475Z'
updated: '2026-12-02T16:36:00.456978Z'
source: https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex
source_domain: help.openai.com
fetched_at: '2026-12-02T15:11:08.104728Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Suggested by codex-usage-limits-by-plan-2026-5-hour-weekly-reset — provider
  help article cited, updated 18 Nov
---

*Suggested by [[codex-usage-limits-by-plan-2026-5-hour-weekly-reset]] — provider help article cited, updated 18 Nov*

*Suggested by [[pricing-chatgpt-learn]] — OpenAI help article on managing usage with Astra in Work and Codex*

# Managing usage with GPT-6 Astra in Work and Codex
Understand model choices, usage allowances, and Ultrafast in Work and Codex.
Updated: 15 hours ago
# Overview
GPT-6 Astra is designed for especially demanding work. This guide explains your Work and Codex allowance, model and reasoning settings, and the options available when you reach a limit.
For GPT-6.2 Astra and GPT-6.2 Sol usage and Ultrafast guidance, see [ChatGPT Work and Codex](https://help.openai.com/articles/20001275).
# How your allowance works in Work and Codex
Your allowance does not correspond to a fixed number of messages or tasks. The amount of work you can complete depends on the model, task, and settings. Check **Settings → Usage** for your remaining allowance and reset times.
Work and Codex share the usage allowance included with your plan. How much work that allowance covers depends on your plan or workspace seat, the model you choose, and the task and settings you use.
Work and Codex usage is included with Plus and Pro plans and Business Standard and Premium seats. See[ _usage limits for your plan_](https://learn.chatgpt.com/docs/pricing#what-are-the-usage-limits-for-my-plan) for details.
Depending on your plan, usage limits may apply over a five-hour window and a weekly window. Where both apply, you need allowance remaining in both to continue:
  * The five-hour limit determines how much usage is included in each window. A new window starts when you send your first message in Work or Codex after the previous window ends.
  * The weekly limit controls how much included work you can use over the weekly usage period.


You may reach the five-hour limit before five hours have passed, even if you still have weekly usage remaining. Check Settings → Usage for your current allowance and reset times. Limits vary by plan. See [Work and Codex usage guidance](https://help.openai.com/en/articles/20001275) and [Business models and limits](https://help.openai.com/en/articles/12003714).
Pro 100, Pro 200 and Pro 500 currently have no five-hour usage limit in Work and Codex. Your plan still has an included usage allowance. Check **Settings → Usage** for your remaining allowance and reset times. See [_About ChatGPT Pro tiers_](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers).
For Plus and Standard Business, the following ranges estimate local messages within a five-hour window:  
| Model  | Plus  | Standard Business  |  
| --- | --- | --- |  
| GPT-6 Astra  | 5–45  | 5–45  |  
| GPT-6.1 Sol  | 15–160  | 15–160  |  
| GPT-6 Sol  | 15–150  | 15–150  |  
| GPT-6 Luna  | 350–3,000  | 350–3,000  |  
These ranges are estimates, not guaranteed message counts. Usage varies with the task, model and settings. Cloud tasks may use more allowance than local messages, and weekly limits may also apply. See the [current usage guide](https://learn.chatgpt.com/docs/pricing#what-are-the-usage-limits-for-my-plan) for details. API usage is billed separately at [API rates](https://platform.openai.com/docs/pricing).
In Chat, GPT-6 Pro is powered by Astra and is available on eligible Pro, Business and Enterprise plans. Its message limits are separate from the shared Work and Codex allowance and vary by plan. Plus includes Astra in Work and Codex, but not GPT-6 Pro in Chat.
For Pro and Business plans, read more about [included Chat allowances](https://help.openai.com/en/articles/20001354-gpt-56-and-gpt-6-pro-in-chatgpt). Enterprise users should refer to the [_ChatGPT Rate Card_](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing#chat-models) for more information on pricing for GPT-6 Pro.
# How tasks use your allowance
Different models can use different amounts of your allowance for the same task. Larger inputs and outputs, higher reasoning settings, Fast mode at the usual rate, and tasks with multiple steps can also increase usage. Through December 31, 2026, ChatGPT Business Standard and Premium seats use included allowance or workspace credits at the Standard speed rate in Fast mode on supported models.
## Choose a model for your task
Work and Codex offer models with different strengths. Choose based on the task, the capability you need, and your preferences for speed and usage.
  * **GPT-6 Astra:** Our most capable model for coding, research, analysis, and complex problem-solving—for example, investigating a difficult bug or working through an unfamiliar problem.
  * **GPT-5.6 Sol:** A strong balance of capability and efficiency for coding, research, and professional work—for example, implementing a feature or synthesizing research.
  * **GPT-5.6 Terra:** A balance of speed, capability, and cost for everyday work—for example, drafting a report, analyzing a document, or making a routine code change.
  * **GPT-5.6 Luna:** A fast, economical option for focused or repetitive tasks—for example, extracting information, categorizing items, or making short edits.


Available models depend on your account and workspace.
If GPT-6.1 Sol is available for your account, you can select it in the model picker and choose from its supported reasoning levels. Available models and settings depend on your account and workspace permissions.
## Choose a reasoning level
Reasoning level controls how much thought the model puts into a task. You can adjust it separately from your model choice.
  * **Lower effort:** A useful starting point when you want a faster response or to make your allowance go further.
  * **Medium effort:** A balance of response time and deeper reasoning.
  * **Higher effort:** Useful for difficult problems that benefit from more extensive analysis. Higher effort can use more of your allowance and does not always produce a better result.


**Lower effort does not mean lower capability across models.** For example, Astra at Low effort can outperform Sol at High effort. If you’ve been getting good results with Sol at High, try Astra at Low or Medium as a starting point.
If a result misses something you asked for, check that the instructions are clear and that the model has the files, connected apps and permissions it needs. Increasing reasoning effort cannot supply missing information or access. Review progress and usage before trying a higher setting.
A reasoning level does not set a fixed amount of usage for a task or guarantee a better result.
# Using Ultrafast
Ultrafast provides lower-latency GPT-6 Astra and GPT-6.1 Sol responses. Its availability and usage depend on your plan:
  * **Pro $500** : Ultrafast uses your included Work and Codex usage first at 8× the Standard rate for the selected model. After that allowance is used, Ultrafast draws from your credit balance at 6× the Standard credit rate for the selected model.
  * **Eligible Enterprise and Edu workspaces:** Check your workspace agreement. When billed in credits, GPT-6 Astra and GPT-6.1 Sol Ultrafast use 6× the selected model’s [Standard credit rate](https://help.openai.com/articles/11481834). Eligible Enterprise agreements with token-based billing in US dollars use 6× the selected model’s [Standard USD token rate](https://help.openai.com/articles/20001415). Workspace permissions also apply.


Other self-serve plans, including Plus, Pro $100, Pro $200, and Business, do not include Ultrafast at launch. Purchasing credits on one of these plans does not enable it.
Before starting an Ultrafast task, review the usage and credit options available for your account. See [ChatGPT Work and Codex](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex) for access details and [About ChatGPT Pro tiers](https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) for Pro plan information.
# Before starting a task
  * Check Settings → Usage before a large task to see your remaining allowance, usage windows and reset times.
  * Choose the model and reasoning level before starting, and review the result before increasing effort.
  * Fast mode usually uses more of your included allowance. Through December 31, 2026, ChatGPT Business Standard and Premium seats use included allowance or workspace credits at the Standard speed rate in Fast mode on supported models. Usual Fast mode usage rates apply after the offer ends. See[ _Fast mode_](https://learn.chatgpt.com/docs/agent-configuration/speed) for supported models and current rates.


If you reach a limit, check Settings → Usage to see which limit you’ve reached and when it resets. Depending on your account, you may be able to wait for the reset, use a saved reset, or continue with eligible credits. Review the options shown for your account. Switching models does not restore allowance in a shared usage pool.
# Banked, automatic, and purchased resets
A banked reset is saved to your account until you use it or it expires. A full banked reset restores the allowances it covers on your plan. [Check which allowances and reset dates can change on your plan.](https://help.openai.com/articles/20001498) A saved reset is used only when it successfully refreshes at least one eligible usage window.
To use a saved reset, open Settings → Usage in the ChatGPT desktop app and select an option such as “1 reset available” or “Full reset.” Check what it resets and when it expires before confirming. If none of the eligible limits needs a reset, it stays available for later. [_Read more about banked resets._](https://help.openai.com/en/articles/20001498-how-banked-codex-resets-work)
An automatic or global reset refreshes the eligible usage limits specified in the announcement. You don’t need to apply it yourself, and it won’t appear as a saved reset in Settings.
[**Purchased instant resets**](https://help.openai.com/en/articles/20001507-paid-weekly-work-and-codex-rate-limit-resets) are available to eligible personal ChatGPT Plus and Pro accounts, depending on your account and billing country. A purchased reset refreshes your five-hour and weekly Work and Codex allowance as soon as checkout succeeds, even if you still have usage remaining. It cannot be saved for later. Purchasing a reset brings your weekly allowance forward. Your new weekly period starts with your first Work or Codex request after the reset, and your next automatic weekly reset is seven days after that request.
## Resets offered during the Astra launch
  * On Sep 3, 2026 and Sep 4, 2026, eligible existing Plus, Pro and Business subscribers in good standing received a banked reset on each day. Business Standard and Premium seats were included.
  * For the Sep 3, 2026 offer, new eligible Plus, Pro and Business accounts needed to be created and subscribed before 10 p.m. PT that day. For the Sep 4, 2026 offer, the cutoff was 8 p.m. PT that day. Business seats also needed to exist before the relevant cutoff.
  * On Sep 7, 2026, an automatic reset refreshed eligible Plus, Pro and Business usage limits. It did not add a saved reset.


The daily reset offers covered the broader Astra launch delay. Individual access issues after launch do not qualify you for an additional reset.
Eligibility and delivery timing depend on the offer, including its plan, region, account-status and availability requirements. A reset restores your allowance. It does not permanently increase your plan’s limits or change how much allowance a task uses.
## Update your ChatGPT desktop app
For desktop update and model access guidance, see [ChatGPT Work and Codex](https://help.openai.com/articles/20001275). Updating does not change your eligibility for a reset.
# Frequently asked questions
## Why have I reached a limit again after using a reset?
A reset restores your allowance, but your plan’s normal limits still apply. If your plan has both five-hour and weekly limits, you can reach the five-hour limit while you still have weekly usage remaining. Open Settings → Usage to see which limit you’ve reached and when it resets. If you’re in a managed workspace and your usage seems incorrect, [contact Support](https://help.openai.com/articles/6614161).
## Why can’t I find my banked reset?
Make sure you’re checking the right account and workspace, then refresh Settings → Usage. Check whether you met the offer’s eligibility requirements and whether the reset has expired. An automatic reset refreshes the eligible limits directly, so it won’t appear as a saved reset. Support can’t check individual eligibility for a free promotional reset or whether one was granted or applied. If you bought an instant reset and your usage wasn’t restored, follow the [paid-reset troubleshooting steps](https://help.openai.com/articles/20001507).
## What’s the difference between a reset, my usage percentage and credits?
A reset refreshes the usage allowance it covers. Your usage percentage shows how much allowance you’ve used or have remaining; check the label to see which. Credits pay for eligible additional usage under their own terms. A reset is not cash or API credit. After using a saved reset, you may see 0% used and no saved resets left. This can mean your allowance was refreshed and the saved reset was used.
## Will buying credits or upgrading give me access to Astra?
Before buying credits or changing plans, check Astra’s availability for the plan, product and workspace you intend to use. Credits pay for usage; they do not add model access.
## Is Astra in Work the same as GPT-6 Pro in Chat?
GPT-6 Pro in Chat is powered by Astra, but Chat has its own model availability and message limits. Work and Codex share a separate usage allowance. Having access to Astra in Work does not automatically include access to GPT-6 Pro in Chat.
## What should I do if a model is missing or shows an error?
Check that you’re signed in to the account and workspace you intend to use and that the model is available for your plan and workspace. Then follow the app update steps above.
If you see a usage-limit message, open Settings → Usage to check your remaining allowance and reset times. Resets refresh usage allowance; they do not change which models your plan or workspace can access.
If the model is still missing or an error continues, contact Support with the error message, if there is one, and the date and time you noticed the problem.
## Can Support investigate my Work or Codex usage?
On personal plans, Support can’t investigate why you reached a limit sooner than you expected or why you used more credits than you expected. We don’t audit individual accounts on request, verify whether a task used the right amount, or provide a breakdown by message or task.
Learn more about [_how much usage your plan includes and why some tasks use more than others_](https://learn.chatgpt.com/docs/pricing#included-usage).
## How can I review my usage?
On a personal plan, open **Settings > Usage** in ChatGPT to check your remaining allowance, reset times, and credit balance.
In the Codex desktop app:
  1. Open **Settings**.
  2. Select **Usage & billing**.
  3. Select **Analytics**.


  * **Credits history** shows credits used over time, grouped by product. Select a period that includes the day you want to check.
  * In **Usage history** , select **By model** to see which models you used across your plan allowance and credits.
  * If you see **Top chats** , select **Credits used** to sort recent chats. Expand a chat to see its models, reasoning effort, and speed when available.


**Top chats** shows recent chats on this device. Each total covers the chat’s lifetime, including work by subagents, even if you select a shorter date range in the charts.
## What happens if there’s an issue with my usage?
We look for errors in how Work and Codex count usage and deduct credits. When we investigate an issue, we can often tell who was affected, even if they haven’t contacted Support.
If a [credit purchase](https://help.openai.com/articles/12642688) or [paid reset](https://help.openai.com/articles/20001507) hasn’t appeared, sign in to the account you used to pay and refresh **Usage**. If the purchase is still missing, contact Support with the purchase date and receipt reference.
## Does using Codex guarantee that my task will be completed successfully?
No. On personal plans, your subscription provides access to Codex and includes a usage allowance. It does not guarantee that Codex will complete a task successfully or produce a particular result within your available usage.
Codex may misunderstand instructions, make mistakes, or produce unexpected results. This work can still count toward your usage limits or consume credits.
OpenAI Support does not issue refunds, restore credits or resets, or grant additional usage solely because Codex did not complete a task as expected. This does not change your eligibility under our existing refund policy or applicable law.
## Need more help? Contact us for product questions, account support and general troubleshooting.
AI Chat
Chat now
AI Phone Call
[1-888-GPT-0090](tel:+18884780090)
Calls may be recorded to improve OpenAI services. If you wish to report content, please use the in-app reporting or the [Report Content Form](https://openai.com/form/report-content/). [Learn more.](https://help.openai.com/articles/11391933-1-888-gpt-0090-openai-help-over-phone)
## Related articles
  * [ ChatGPT Work and Codex Use Chat or Work in ChatGPT, or switch to Codex for software development. ](https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex)
  * [ ChatGPT Rate Card (Business, Enterprise/Edu credit-based pricing) Learn how credit rates work for ChatGPT Chat, Work, and Codex for Business & Enterprise/Edu plans. ](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing)
  * [ ChatGPT Rate Card (Enterprise token-based pricing) Learn how token rates work for ChatGPT models and features across Chat, ChatGPT Work, and Codex. ](https://help.openai.com/en/articles/20001415-chatgpt-rate-card-enterprise-token-based-pricing)


## Was this article helpful?
