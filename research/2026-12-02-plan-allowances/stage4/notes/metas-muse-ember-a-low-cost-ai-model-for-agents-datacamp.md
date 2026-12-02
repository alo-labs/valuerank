---
title: 'Meta''s Muse Ember: A Low-Cost AI Model for Agents | DataCamp'
id: metas-muse-ember-a-low-cost-ai-model-for-agents-datacamp
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:13:49.887052Z'
updated: '2026-12-02T16:36:00.669032Z'
source: https://www.datacamp.com/blog/muse-ember
source_domain: www.datacamp.com
fetched_at: '2026-12-02T15:13:49.608921Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: This week, Meta announced Muse Ember, its smallest model. Ember doesn't compete
  on hard reasoning tasks. Instead, it ...
utility_score: 9.0
---

[Skip to main content](https://www.datacamp.com/blog/muse-ember#main-content)
Contents
This week, Meta [announced Muse Ember](https://research.meta.ai/blog/muse-ember), its smallest model. Ember doesn't compete on hard reasoning tasks. Instead, it does the repeated steps of an agent workflow, while a larger model like [Muse Wonder](https://www.datacamp.com/tutorial/meta-muse-wonder-tutorial) does the planning.
Muse Ember costs $0.10 per million input tokens and $0.50 per million output tokens for prompts up to 200,000 tokens. Meta says it delivers more intelligence per dollar than [Claude Haiku 5.5](https://www.datacamp.com/blog/claude-haiku-5-5) and [GPT-6 Luna](https://www.datacamp.com/blog/gpt-6-sol-and-luna), and that it matches Haiku's best Artificial Analysis Intelligence Index score at about a third of the cost per task.
In this article, I'll walk you through what Muse Ember is, how its benchmarks and pricing compare, and where it's placed when compared to the larger Muse models.
But what is an AI Agent? Enroll in our [Introduction to AI Agents](https://www.datacamp.com/courses/introduction-to-ai-agents) course and understand the fundamentals in just 90 minutes.
## What Is Meta Muse Ember?
Muse Ember is a lightweight multimodal reasoning model from Meta Superintelligence Labs. It's built for the work agents repeat all day, such as tool calls, coding subtasks, routing, data extraction, and long-document work.
It takes text, image, audio, and video inputs, so an agent doesn't need a separate model for each. The context window is 1 million tokens, and it can produce up to 512,000 output tokens. You can use it through [Muse Code](https://developer.meta.com/ai/products/muse-code) and the [Meta Model API](https://developer.meta.com/ai/).  
| Muse Ember  |  
| --- |  
| Developer  | Meta Superintelligence Labs  |  
| Model ID  | muse-ember-1.0  |  
| Input types  | Text, image, audio, video  |  
| Context window  | 1,000,000 tokens  |  
| Maximum output  | 512,000 tokens  |  
| API support  | Responses API  |  
| Availability  | Muse Code, Meta Model API  |  
Meta says it's the "smallest" model, but that just refers to its position in Meta's model portfolio. The announcement doesn't state a parameter count.
## Why Meta Built Muse Ember for AI Agents
A chatbot makes one model call per answer, while an agent makes hundreds of them in a session. Meta says most of its tokens go to small, structured steps. For example:
  * Retrieval: Read a file or open a document
  * Tool calls: Run a test or call an API
  * Routing: Send each request to the right workflow
  * Edits: Update an application after a targeted code change


Most of these steps don't need a frontier-level model, but the cost adds up. Even a small saving per call matters when an agent makes hundreds or thousands of them.
Meta's answer is a division of labor: "Muse Wonder plans, Muse Ember handles the volume." Wonder takes the hard reasoning, and Ember runs the repeated steps.
Let's say a team migrates a large codebase to a new framework. Wonder plans the order of changes and splits the work into tasks. Ember then reads each file, makes the targeted edit, and runs the tests, hundreds of times over.
## Muse Ember Benchmarks
[Meta's claim](https://research.meta.ai/blog/muse-ember) is that Muse Ember delivers competitive intelligence at a much lower cost than other small models. On the Artificial Analysis Intelligence Index, Ember and Claude Haiku 5.5 both score 36, and GPT-6 Luna scores 28. The difference is cost per task: about $0.14 for Ember, versus about $0.41 for Haiku and $0.15 for Luna.  
| Benchmark  | Muse Ember  | Claude Haiku 5.5  | GPT-6 Luna  |  
| --- | --- | --- | --- |  
| **Artificial Analysis Intelligence Index**  |  
| **AutomationBench-AA**  | 37.8%  | 13.9%  | 20.2%  |  
| **Agents’ Last Exam**  | 61.6%  | 57.0%  | 57.1%  |  
| **Terminal-Bench 4.0**  | 40.9%  | 39.2%  | 16.4%  |  
| **FrontierCode 2.0-AA**  | 27.2%  | 34.9%  | 25.2%  |  
Meta reported these results on November 9, 2026, at maximum reasoning effort. The Intelligence Index, AutomationBench-AA, and FrontierCode 2.0-AA come from Artificial Analysis. Agents' Last Exam is a Meta-internal evaluation. [Terminal-Bench 4.0](https://www.datacamp.com/blog/terminal-bench-4) uses each model's best published harness. You can find the full details in Meta's [evaluation report](https://research.meta.ai/static/muse-ember-evaluation-report).
### Agentic workflows
Ember's biggest lead is on AutomationBench-AA, which measures end-to-end business workflows. It scores 37.8%, versus 13.9% for Haiku and 20.2% for Luna.
On Agents' Last Exam, the lead is a bit smaller - 61.6%, versus 57.0% and 57.1%. That one is a Meta-internal evaluation on a Linux subset, so it's Meta's own result.
### Coding
Ember scores 40.9% on Terminal-Bench 4.0, versus 39.2% for Haiku and 16.4% for Luna. But each model ran in its own harness, so the comparison isn't an equal one. On the Artificial Analysis Coding Agent Index, Ember scores 46, versus 37 for Haiku and 31 for Luna.
Haiku wins on FrontierCode 2.0-AA, which judges engineering tasks on mergeability. It scores 34.9%, versus 27.2% for Ember and 25.2% for Luna.
### Multimodal tasks
Against Haiku, the multimodal gaps are not that noticeable. On OSWorld 2.1, a computer-use test, Ember scores 69.5% with partial-credit scoring, versus 68.9% for Haiku and 50.5% for Luna.
On PerceptionBench, which measures fine visual detail, it scores 80.6% with tools, versus 78.6% and 62.8%. Both are Meta-internal evaluations. On GDP.pdf-AA, which covers professional work over long documents, Ember and Luna tie at 22.8%, and Haiku scores 20.8%.
## Muse Ember vs Claude Haiku 5.5 and GPT-6 Luna
All three models list at $0.10 per million input tokens and $0.50 per million output tokens for short prompts. That's why it's important to compare them and note the differences.
On intelligence per dollar, [Meta says](https://research.meta.ai/blog/muse-ember) Ember matches Haiku's best Intelligence Index score at about a third of the cost per task, which is roughly $0.14 versus $0.41. The token prices are the same, so the gap comes from how many tokens each model uses per task. Luna costs about the same as Ember at $0.15 per task, but it scores 28 instead of 36.
Ember also leads Meta's agentic and multimodal tests. It's the only one of the three that takes audio and video, and it allows up to 512,000 output tokens, versus 128,000 for the other two. The context windows are about equal.
Haiku is stronger in one place. It scores higher on FrontierCode 2.0-AA, which judges engineering tasks by mergeability. This is important if your agents write code that goes straight into a repository.
Ember looks like a good option for high-volume workflows built from routine steps. But Meta chose and reported these comparisons, so test it on your own workload before you switch.  
| Muse Ember  | Claude Haiku 5.5  | GPT-6 Luna  |  
| --- | --- | --- |  
| **Price per 1M tokens (input/output)**  | $0.10 / $0.50  | $0.10 / $0.50  | $0.10 / $0.50  |  
| **Higher rates start above**  | 200K tokens  | 100K tokens  | 272K tokens  |  
| **Context window**  | 1M tokens  | 1M tokens  | 1.05M tokens  |  
| **Maximum output**  | 512K tokens  | 128K tokens  | 128K tokens  |  
| **Input types**  | Text, image, audio, video  | Text, image  | Text, image  |  
| **Index score**  |  
| **Cost per Index task**  | About $0.14  | About $0.41  | About $0.15  |  
Index scores and cost per task are at maximum reasoning effort. Pricing details for [Haiku 5.5](https://www.ssdnodes.com/learn/claude-haiku-5-5-price-and-uses) and [GPT-6 Luna](https://llmlearner.com/models/gpt-6-luna) come from their published rates.
## Muse Ember Pricing and Availability
Here's what Muse Ember costs per million tokens for prompts of up to 200,000 input tokens:  
| API Usage  | Price per 1M tokens  |  
| --- | --- |  
| Input  | $0.10  |  
| Cached input  | $0.004  |  
| Output  | $0.50  |  
Longer prompts cost more. Above 200,000 input tokens, Meta's rates rise to $0.30 for input and $1.50 for output, and cached input goes up to $0.012.
That's three times the short-prompt price. So the headline pricing doesn't apply to every context length, and if your agents regularly send very large prompts, plan around that.
The API model ID is `muse-ember-1.0`, and Ember supports the Responses API. You can use it through Muse Code and the Meta Model API. Meta also lists it on [Google Cloud](https://cloud.google.com/products/model-garden/meta) and Oracle Cloud.
## How Muse Ember Fits into Meta's AI Model Family
Meta describes its Muse models as a portfolio, with each one built for a different task.
### Muse Wonder
[Wonder](https://www.datacamp.com/blog/muse-wonder-and-muse-wonder-full) is for the hardest problems, such as difficult reasoning and complex tasks. In an agent workflow, it's the model that plans.
### Muse Spark
[Spark](https://www.datacamp.com/blog/muse-spark) is for coding and broader agentic workflows. In Meta's comparison, Spark 1.3 scores 37 on the Intelligence Index versus 36 for Ember, but it costs $2.39 per task versus $0.14. Its list price is $1.25 per million input tokens and $4.25 per million output tokens.
### Muse Ember
Ember is for repeatable coding and agentic tasks at scale. Meta says it's also the first model trained with Muse Wonder Full.
## What Can Developers Build with Muse Ember?
Meta's announcement and its early testers point to a few concrete uses:
  * Document analysis: Box used it to score contracts against a negotiation playbook, clause by clause
  * Repository work: Cloudflare used it for multi-repo investigation, and Meta says it can run tests and make targeted fixes
  * Multimodal extraction: It can read scanned documents or work from meeting recordings
  * Cross-app workflows: It can get records and update systems across applications


Let's say a customer-support agent receives a refund request with a screenshot attached. The larger model decides how to resolve the case. Ember then reads the screenshot, gets the order record, and updates the ticket.
The same sequence runs for every ticket, so the price per call determines what the whole queue costs.
## What Muse Ember Means for the Future of AI Agents
The number to watch is the cost per completed task, not the cost per token. A model with a low token price can still be expensive if it needs a lot of tokens to finish a job.
That changes how you choose models. Instead of looking for the strongest one, you match each step to the right capability and price. A larger model plans, a smaller one runs the repeated steps, and a multimodal model like Ember reads screenshots and recordings without a separate model for each.
With long autonomous workflows, the routine steps have to be cheap for the whole run to be affordable.
But Meta isn't the only lab that sells a small model for this role. Haiku 5.5 and GPT-6 Luna list at the same token price, so keep them in mind.
## Conclusion
Muse Ember is built for repetitive work AI agents do all day. It costs $0.10 per million input tokens and $0.50 per million output tokens, has a 1 million token context window, and takes text, image, audio, and video inputs. Meta reports that it matches Haiku 5.5’s score on the Artificial Analysis Intelligence Index at about a third of the cost per task.
It’s meant to work next to larger models like Muse Wonder, which plans while Ember runs the repeated steps. But Meta ran most of these comparisons, and your own results and savings will depend on your workload and evaluation setup.
But the important takeaway is that if Meta is right, the next competitive edge in AI agents may come as much from how smartly a system splits the work as from how capable its largest model is.
What are the [Best AI Agents in 2026?](https://www.datacamp.com/blog/best-ai-agents) Read our blog post to compare frameworks, no-code tools, enterprise platforms, and get step-by-step guidance to choose and deploy agentic automation.
Author
Dario Radečić
Senior Data Scientist based in Croatia. Top Tech Writer with over 700 articles published, generating more than 10M views. Book Author of Machine Learning Automation with TPOT.
## FAQs
What is Muse Ember?⌄
**Muse Ember is Meta's smallest model, from Meta Superintelligence Labs. It's a lightweight multimodal reasoning model that takes text, image, audio, and video inputs, and it has a 1 million token context window.**
What is Muse Ember used for?⌄
**It's built for the repeated work AI agents do, such as tool calls, coding subtasks, routing, and data extraction. Meta pairs it with a larger model like Muse Wonder, which plans while Ember does the repeated steps.**
How much does Muse Ember cost?⌄
**For prompts of up to 200,000 input tokens, it costs $0.10 per million input tokens, $0.004 per million cached input tokens, and $0.50 per million output tokens. Above 200,000 input tokens, input rises to $0.30 and output to $1.50 per million tokens.**
Is Muse Ember better than Claude Haiku 5.5 at coding?⌄
**Not on every test. Ember scores 40.9% on Terminal-Bench 4.0 versus 39.2% for Haiku, and 46 versus 37 on the Coding Agent Index. But Haiku leads on FrontierCode 2.0-AA, 34.9% versus 27.2%.**
How can I access Muse Ember?⌄
**You can use it through Muse Code and the Meta Model API as`muse-ember-1.0` , and it supports the Responses API. Meta also lists it on Google Cloud and Oracle Cloud.**
## Topics
[Artificial Intelligence](https://www.datacamp.com/blog/category/ai)
Learn with DataCamp
Course
### [Implementing AI Solutions in Business](https://www.datacamp.com/courses/implementing-ai-solutions-in-business)
2 hr57.3K
Discover how to extract business value from AI. Learn to scope opportunities for AI, create POCs, implement solutions, and develop an AI strategy.
[See Details →](https://www.datacamp.com/courses/implementing-ai-solutions-in-business)[Start Course](https://www.datacamp.com/users/sign_up?redirect=%2Fcourses%2Fimplementing-ai-solutions-in-business%2Fcontinue)
Course
### [Artificial Intelligence (AI) Strategy](https://www.datacamp.com/courses/artificial-intelligence-ai-strategy)
3 hr22.3K
Learn how to blend business, data, and AI, and set goals to drive success with an effectively scalable AI Strategy.
[See Details →](https://www.datacamp.com/courses/artificial-intelligence-ai-strategy)[Start Course](https://www.datacamp.com/users/sign_up?redirect=%2Fcourses%2Fartificial-intelligence-ai-strategy%2Fcontinue)
## Create Your Free Account
Practice and track your progress.
[Continue with Google](https://www.datacamp.com/users/auth/openid_connect?kc_idp_hint=google&redirect=%2Fblog%2Fmuse-ember%3Ftutorial-registration%3Dcomplete%23tutorial-registration-signup-form)Show more optionsBy continuing, you accept our [Terms of Use](https://www.datacamp.com/terms-of-use), our [Privacy Policy](https://www.datacamp.com/privacy-policy) and that your data is stored in the USA.
[See More →](https://www.datacamp.com/category/artificial-intelligence)
## Related
blog
### [Muse Glimmer: Meta's Open Agentic Model That Runs on Your Device](https://www.datacamp.com/blog/muse-glimmer)
Meta Superintelligence Labs released Muse Glimmer, a 30B open-weight agentic model that runs locally on a single 24 GB consumer GPU. Here's what it does and how it works.
Matt Crabtree• 10 min
blog
### [Meta Muse: The Personal AI Agent Built for Everyone](https://www.datacamp.com/blog/muse-agent)
Meta's Muse is a personal AI agent that runs on a dedicated secure VM and does real tasks for you, from booking travel to lowering bills.
Matt Crabtree• 10 min
blog
### [Muse Image: Meta's New AI Image Model Explained](https://www.datacamp.com/blog/meta-muse-image)
Meta's Superintelligence Labs releases Muse Image, an agentic image model that reasons through prompts and can pull public Instagram photos into your creations.
Matt Crabtree• 10 min
blog
### [Muse Wonder and Muse Wonder Full: Meta’s Newest AI Agent Models](https://www.datacamp.com/blog/muse-wonder-and-muse-wonder-full)
Muse Wonder Full leads Meta's DeepSWE and SWE-Marathon comparisons, while regular Wonder brings a 1M context window to the API at 4/20 per million tokens.
Khalid Abdelaty• 15 min
blog
### [Muse Spark 1.3: Meta's Agentic and Coding Model Update](https://www.datacamp.com/blog/muse-spark-1-3)
Meta's Muse Spark 1.3 improves agentic workflows and coding, using ~20% fewer tool calls and ~25% fewer tokens than 1.2, with a 1M context window.
Matt Crabtree• 10 min
blog
### [Muse Spark 1.1: Meta's Agentic Reasoning Model and the New Meta Model API](https://www.datacamp.com/blog/muse-spark-1-1)
Meta released Muse Spark 1.1, a multimodal reasoning model built for agentic tasks, alongside a public preview of the Meta Model API for developers.
Matt Crabtree• 8 min
[See More →](https://www.datacamp.com/blog/category/ai)
