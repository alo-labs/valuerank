---
title: Tencent Launches Hy4 flash to Power High-Speed, Cost-Efficient AI Deployment
  for Everyday Workflows - Tencent
id: tencent-launches-hy4-flash-to-power-high-speed-cost-efficient-ai-deployment-for
tags:
- tencent-hy4flash-allowance-76467f
created: '2026-12-17T06:07:18.232252Z'
source: https://www.tencent.com/tencent-launches-hy4-flash-to-power-high-speed-cost-efficient-ai-deployment-for-everyday-workflows/
source_domain: www.tencent.com
fetched_at: '2026-12-17T06:07:18.231590Z'
fetch_provider: builtin
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
utility_score: 10.0
---

Tencent Launches Hy4 flash to Power High-Speed, Cost-Efficient AI Deployment for Everyday Workflows - Tencent
Skip to main content
Tencent today announced the release of Hy4 flash, the latest addition to its Hy model family. Hy4 flash has 224 billion total parameters (including 64 billion Engram parameters) with only 12 billion active parameters, and supports multimodal inputs and a context length of up to 1M tokens. It is the most cost-effective Hy model to date, priced at approximately US$0.070 per million input tokens, US$0.281 per million output tokens, and US$0.003 per million cached input tokens — a substantial reduction from Hy4.
Hy4 flash vs Hy4 API Price Comparison in USD (
https://hy.tencent.ai/research/hy4-flash
)
To achieve this level of cost performance while maintaining strong intelligence and practical utility, the Tencent Hy team made a series of engineering choices across the model pipeline:
Pre-training:
Hy4 flash incorporates hybrid attention, LatentMoE, and Engram architectural features. The KV cache size is just 1/24 that of Hy3 and 1/6 that of Hy4. Extensive scaling ladder experiments were conducted to ensure performance met expectations.
Post-training:
Drawing directly from Hy4’s architecture, the model inherits strong general intelligence. Reinforcement learning cuts average end-to-end task output tokens by 50 percent.
Evaluation:
The team built WorkIndex, an internal benchmark based on typical WorkBuddy tasks, paired with human evaluations, focusing on deliverable quality, single-turn output length, and task turnaround time rather than public benchmark scores detached from everyday work.
Inference:
Combining optimization using megakernel, 4-bit quantization, and DFly techniques, Hy4 flash achieves decoding speeds exceeding 150 tokens per second, enabling low-cost deployment at scale.
As a result, Hy4 flash slightly outperforms the larger Hy4 Preview (770 billion total parameters, 49 billion active parameters) in overall effectiveness, at a significantly lower cost. Based on the internal WorkIndex benchmark, which covers PowerPoint deck creation and editing, document editing, spreadsheet repair, audio/video processing, and visual understanding tasks typical of use with WorkBuddy — Hy4 flash delivers a per-task cost of just 1/13 that of Hy4 Preview, 1/20 that of Hy4, and 1/8 that of DeepSeek-V4.1-Flash-1017 (Max tier, peak-hour pricing).
Figure 1: Performance and cost across internal and external tasks. WorkIndex comprises 8 internal evaluation sets (slide creation, slide editing and human-AI co-writing, Markdown human-AI co-writing, document editing, spreadsheet repair, audio/video processing, and visual understanding). Open Benchmarks includes 7 public agent evaluation sets (DeepSWE, ProgramBench, Terminal-Bench 4.0, APEX-Agents, AutomationBench, HLE, and OSWorld 2.1).
Figure 2: On the internal WorkIndex benchmark, Hy4 flash significantly reduces task costs (RMB) compared to previous-generation models.
Additionally, in a blind evaluation with 85 internal Tencent WorkBuddy users across 259 tasks in 27 categories, Hy4 flash achieved user satisfaction close to Claude Haiku 5.5, with the significantly lower per-task cost among all models evaluated and the shortest task completion time.
Figure 3: Blind Evaluation Test results for Hy4 flash (in RMB)
Hy4 flash is now available across Tencent Cloud TokenHub, WorkBuddy, Yuanbao, WeCom, QQ, ima, and Marvis, with OpenRouter integration coming soon. From now till November 30, users can access Hy4 flash for free on WorkBuddy, and get 50 percent off standard pricing via Tencent Cloud TokenHub.
Guided by a core commitment to practical AI, Tencent Hy continues to push the boundaries of intelligence while delivering exceptional cost performance.
Hy4, released on November 4, joined the ranks of the world’s leading open-source AI models, ranking second among Chinese models on the Artificial Analysis Intelligence Index and first among open-source models on the Agent Arena leaderboard.
With Hy4 flash, Tencent Hy achieves a stronger balance of intelligence and efficiency for real-world productivity tasks. The team recommends Hy4 flash for most everyday tasks, including deep research, document processing, PowerPoint deck generation, simple front-end displays, and computer use, while directing users to the more capable Hy4 for complex tasks such as long-horizon software engineering. Tencent Hy also plans to open-source Hy4 flash with frequent iterations to continuously improve its practical utility and efficiency for real-world work.
Share this
Related news
See all
Corporate
Innovation
Tencent Launches Hy3D 3.6 to Advance Professional 3D Asset Generation
November 30, 2026
Stories
Innovation
Inside Hy4: Tencent’s AI Team Answers Reddit’s Questions
November 27, 2026
Stories
Innovation
Go From Brief to Draft Report with WorkBuddy
November 19, 2026
Stories
For consumers
+2 more
AI for Good: Making Technology Work for More People
November 10, 2026
Home
»
Tencent Launches Hy4 flash to Power High-Speed, Cost-Efficient AI Deployment for Everyday Workflows
Who we are
Our story
Our management team
Our vision and mission
What we create
For consumers
For business
For the future
Everything we create
Our actions
Environmental
Social
Governance
Reports
Investors
Results
Investor news
Financial reports
Announcements
Investor kit & calendar
Equity & bond information
Shareholder information
Newsroom
All news
Media resources
Events
Careers
Contact
您的Cookies偏好
欢迎来到Tencent.com！我们希望使用分析型Cookies和类似技术 (“Cookies”) 来改善我们的网站。Cookies收集的信息不会识别您个人。有关我们使用的Cookies的类型以及您的偏好选项（包括如何更改您的偏好设置）的更多信息，请查看此处的
Cookies政策
。
接受所有分析型Cookies
拒绝所有分析型Cookies
您的Cookies偏好
歡迎來到Tencent.com！我們希望使用分析型Cookies和類似技術 (“Cookies”) 來改善我們的網站。Cookies收集的信息不會識別您個人。有關我們使用的Cookies的類型以及您的偏好選項（包括如何更改您的偏好設置）的更多信息，請查看此處的
Cookies政策
。
接受所有分析型Cookies
拒絕所有分析型Cookies
Your cookie preferences
Welcome to Tencent.com! We would like to use analytics cookies and other similar tracking technologies (“Cookies”) to help us improve our website. The Cookies collect information in a way that does not directly identify anyone. For more information about the Cookies we use and your options (including how to change your preferences), see
                          our cookies policy
here
.
Accept all analytics cookies
Reject all analytics cookies