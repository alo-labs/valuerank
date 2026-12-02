---
title: GPT-6.2 Sol 是什么？怎么用、额度、价格与 6.1 Sol 区别 - GetPlus
id: gpt-62-sol-是什么怎么用额度价格与-61-sol-区别-getplus
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:51.179107Z'
updated: '2026-12-02T16:36:00.441210Z'
source: https://www.getplus.ai/gpt-6-2-sol
source_domain: www.getplus.ai
fetched_at: '2026-12-02T15:10:50.900408Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'GetPlus (reseller, checked 2026-11-18): restates OpenAI 6.2 Sol Plus 17-180
  msgs/5h (6.1 Sol 15-160), credits 50/250 vs Astra 200/1000, Pro no 5h limit; reseller
  listing claims Pro 100 Codex weekly about $1,100 (unsourced marketing). Secondary,
  commercial.'
utility_score: 9.0
---

## 想在 Work 和 Codex 里多用新模型？可以在本页开通 Pro
Plus 每 5 小时有条数估算；Pro 目前没有 5 小时限制（每周额度仍可能有，以 Usage 页面显示为准），Pro 200 美元档还能开 Ultrafast。页面底部是 Pro 购买工作台；API 按 Token 计费，和会员是两套费用。
## GPT-6.2 Sol 在哪里能用？哪些会员能用？
Plus 及以上会员都能用，入口是 ChatGPT Work 和 Codex，API 也已开放。最容易搞混的是普通聊天：官方没有把这个新模型列进普通 ChatGPT 对话。  
| 入口  | 状态  | 说明  |  
| --- | --- | --- |  
| ChatGPT Work  | 已开放  | Plus、Pro、Business 直接可用，网页、手机和桌面端都有。新建的 Work 对话默认就用这个新模型（个人会员默认 Light 档）。  |  
| Codex（App 和 CLI）  | 已开放  | 在模型选择里切到 GPT-6.2 Sol；命令行写 codex --model gpt-6.2-sol。  |  
| Enterprise、Edu 工作区  | 要管理员开启  | 两个 6.2 模型在这两类工作区默认关闭，管理员在工作区模型设置里打开后才能选。  |  
| API  | 已开放  | 模型名写 gpt-6.2-sol，按 Token 计费，和会员额度分开算。  |  
| 普通 ChatGPT 对话  | 官方未列出  | 官方写的入口只有 ChatGPT Work 和 Codex。上一代 6.1 Sol 也只在 Work 和 Codex，普通聊天的模型列表里看不到它不是账号出了问题。  |  
## GPT-6.2 比 GPT-6.1 Sol 强在哪？
价格没变，干活更省额度：同一个会员套餐里能完成的任务变多了，同样多的 Token，扣的额度单价只有 Astra 的四分之一。
### 同样的会员额度能干更多活
官方说法：换成 6.2 Sol 后，在同一个付费套餐里能完成的任务比 GPT-6.1 Sol 多。Plus 每 5 小时的本地消息估算从 15～160 条提到 17～180 条。
### 按 Token 扣额度，单价是 6.2 Astra 的四分之一
在 Work 和 Codex 里按 Token 扣额度时，6.2 Sol 每百万输入 Token 记 50 credits、输出记 250 credits；6.2 Astra 分别是 200 和 1,000。这是同样多 Token 下的单价比较，实际一次任务用多少 Token 两个模型可能不同。官方建议日常活用 Sol，最难的项目再用 Astra。
### Pro 可以开 Ultrafast
Pro 200 美元档可以让 6.2 Sol 跑 Ultrafast 模式；Pro 500 美元档 6.2 Sol 和 6.2 Astra 都能开。Ultrafast 更快，但会更快用掉额度。
### 上下文 105 万 Token
API 上下文窗口 1,050,000 Token，单次输出最多 128,000 Token，知识截止到 2026 年 6 月 1 日；支持文字和图片输入。
## Plus 用新模型每 5 小时能发多少条？
按官方估算，Plus 每 5 小时能发 17～180 条本地消息，比 6.1 Sol 多一点，大约是 6.2 Astra 的三倍。范围很宽是因为条数取决于任务大小；云端任务可能消耗更多额度，每周额度也可能另有限制。Pro 目前没有 5 小时限制。  
| 模型  | Plus 每 5 小时（本地消息估算）  |  
| --- | --- |  
| GPT-6.2 Astra  | 6～50 条  |  
| GPT-6.2 Sol  | 17～180 条  |  
| GPT-6 Astra  | 5～45 条  |  
| GPT-6.1 Sol  | 15～160 条  |  
## GPT-6.2 Sol API 多少钱？
和 6.1 Sol 一样：模型名写 `gpt-6.2-sol`，标准价按每百万 Token 计费：
输入
$2 / 100万 Token
缓存输入
$0.10 / 100万 Token
输出
$10 / 100万 Token  
| 计费档  | 输入  | 缓存输入  | 输出  |  
| --- | --- | --- | --- |  
| 标准（Standard）  | $2.00  | $0.10  | $10.00  |  
| 批量（Batch）  | $1.00  | $0.05  | $5.00  |  
| 加速（Fast）  | $4.00  | $0.20  | $20.00  |  
  * 上表是单次输入不超过 272K Token 的价格。输入超过 272K 时，整次请求的输入和缓存价翻倍、输出价乘 1.5。
  * 缓存写入另收费：标准档保留 30 分钟每百万 Token 2.50 美元，保留 12 小时 5 美元。


以上是 API 用量价格（美元 / 每百万 Token），不是 Plus、Pro 会员价格，买会员也不能免费调 API。调用时推理强度不能设成 none，最低从 low 起。
## 6.2 Sol、6.2 Astra 和 6.1 Sol 怎么选？
日常用 Sol，最难的活再切 Astra。官方的分工是：Astra 留给最难的项目，Sol 负责日常写代码、写作和多步骤任务。  
| 模型  | 适合做什么  | API 输入 / 输出  | 怎么选  |  
| --- | --- | --- | --- |  
| GPT-6.2 Sol  | 日常写代码、写作、跨多份资料的多步骤任务  | $2 / $10  | 大多数人的默认选择：新 Work 对话就从它开始，Plus 额度约是 6.2 Astra 的三倍。  |  
| GPT-6.2 Astra  | 最难的项目：在现有代码库里改功能并测试、按模板做幻灯片  | $8 / $40  | Sol 搞不定、又值得多花额度的硬任务再切过去。  |  
| GPT-6.1 Sol  | 上一代 Sol  | $2 / $10  | 价格一样但额度更少，已有流程没必要再停在 6.1。  |  
## 关于 GPT-6.2 Sol 的常见问题
ChatGPT Plus 能用 GPT-6.2 Sol 吗？
能。官方写明它对 Plus、Pro、Business、Enterprise 和 Edu 开放（后两类要管理员先开启），入口是 ChatGPT Work 和 Codex。Plus 每 5 小时大约能发 17～180 条本地消息，具体看任务大小；Pro 目前没有 5 小时限制。
为什么我在普通 ChatGPT 聊天里找不到 GPT-6.2 Sol？
因为官方只把它放进了 ChatGPT Work 和 Codex，没有写进普通聊天的模型列表。去 Work 里新建对话（默认就是它），或在 Codex 里切换模型即可。
GPT-6.2 Sol 和 GPT-6.1 Sol 有什么区别？
6.2 Sol 是 6.1 Sol 的升级版：API 价格不变，同样的会员额度能完成更多任务（Plus 每 5 小时的估算从 15～160 条提到 17～180 条），Pro 200 美元档还能开 Ultrafast。
GPT-6.2 Sol API 价格是多少？
标准价按每百万 Token 计：输入 2 美元、缓存输入 0.10 美元、输出 10 美元，和上一代相同；批量处理减半，Fast 加速翻倍。这是 API 费用，和 Plus、Pro 会员额度分开算。
GPT-6.1 Sol 会下线吗？
暂时没有。2026 年 11 月 18 日查 OpenAI 的 API 下线清单，里面没有 gpt-6.1-sol；ChatGPT Work 和 Codex 里也还能选它。以官方后续通知为准。
Codex 里怎么切到 GPT-6.2 Sol？
Codex App 在模型选择里点 GPT-6.2 Sol；命令行用 codex --model gpt-6.2-sol，或 codex exec -m gpt-6.2-sol。看不到这个选项时先把 Codex 升到最新版本。
信息来源（2026 年 11 月 18 日核对）：
  * [OpenAI Codex 更新日志（2026-11-17）](https://developers.openai.com/codex/changelog)
  * [OpenAI API 模型页：GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
  * [ChatGPT Work 与 Codex 价格和额度说明](https://learn.chatgpt.com/docs/pricing)


继续阅读：
[上一代 GPT-6.1 Sol 介绍](https://www.getplus.ai/gpt-6-1-sol)[ChatGPT Pro 充值与套餐](https://www.getplus.ai/chatgpt-pro)[Codex 使用入口](https://www.getplus.ai/codex)[GPT-6 模型怎么选](https://www.getplus.ai/codex/gpt-6-moxing-duibi)[更快更便宜的 GPT-6.1 Terra](https://www.getplus.ai/codex/gpt-6-1-terra)
## ChatGPT Pro 购买工作台
选择 Pro 套餐，填写联系方式后即可在本页下单。
现在就能开通
### ChatGPT Pro 10x（原5x）
官方 $100/月
/月
  * Codex 周额度约 $1,100
  * 10-30 起额度翻倍到 10x
  * 30 天质保，掉号补偿


现在就能开通
### ChatGPT Pro 20x
官方 $200/月
约¥1380/月
  * 新版额度以账号 Usage 页面显示为准，不固定承诺倍数或消息数
  * 30 天质保，掉号补偿
  * 可开发票、对公合同齐全


手机号仅用于质保与找回订单，与充值账号无关
需要企业发票开票价差额 +$7.48我不需要企业发票，并同意本订单不开票
请在下单前选择其中一项；需要开票请务必选择企业发票，选择不需要开票后，订单一律不支持改选、人工补开或补差价补开。
我已阅读并同意[《服务条款》](https://www.getplus.ai/terms)与[《隐私政策》](https://www.getplus.ai/privacy)立即支付¥800
由 Stripe 安全收单 · 支付成功后自动进入订单页
