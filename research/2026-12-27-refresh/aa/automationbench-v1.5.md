# AutomationBench-AA v1.5 — 100-task precondition note (WBS 1.1)

Fetch instant (UTC): 2026-12-27T07:29:34Z (fetch window 2026-12-27T07:29:34Z–2026-12-27T07:29:34Z)
Requested URL named in the plan (e.g.): https://artificialanalysis.ai/evaluations/automationbench — returned HTTP 404 (x-matched-path /404); see "URL correction" below. The live evaluation page in AA's sitemap is https://artificialanalysis.ai/evaluations/automationbench-aa

Saved page: automationbench-eval-2026-12-27.html (next to this note, in research/2026-12-27-refresh/aa/)
Response headers: automationbench-eval-headers-2026-12-27.txt (curl -D dump of the same fetch)
SHA-256 (saved HTML): 73c8de55c2665510a2737048eaa9933037e7e78d3d8d5e52ec2305189d65116c

Response headers (verbatim, from automationbench-eval-headers-2026-12-27.txt):

```
HTTP/2 200 
age: 113527
cache-control: public, max-age=0, must-revalidate
content-security-policy: frame-ancestors 'self' https://us.posthog.com
content-type: text/html; charset=utf-8
date: Fri, 25 Dec 2026 23:57:25 GMT
etag: "cdrfixkgfzd43c"
referrer-policy: strict-origin-when-cross-origin
server: Vercel
strict-transport-security: max-age=63072000
vary: rsc, next-router-state-tree, next-router-prefetch, next-router-segment-prefetch
x-content-type-options: nosniff
x-frame-options: SAMEORIGIN
x-matched-path: /en/evaluations/automationbench-aa
x-nextjs-prerender: 1
x-nextjs-stale-time: 300
x-vercel-cache: HIT
x-vercel-id: syd1::sfo1::49cj9-1798356574328-34fbdecdcca1
content-length: 611954
```

## URL correction

The plan's example URL https://artificialanalysis.ai/evaluations/automationbench returned HTTP/2 404
(x-matched-path: /404, content-length 16880, saved and then overwritten by the correct fetch — the file on
disk is only the correct page; its SHA-256 above is for that file). AA's sitemap.xml (fetched the same
session) lists https://artificialanalysis.ai/evaluations/automationbench-aa, which returned HTTP/2 200
and is the page archived here. No other change was made on the strength of the 404.

## Quoted sentences (score covers 100 tasks; cost is per task over the same run)

> "AutomationBench measures agentic task completion across simulated SaaS application environments. AutomationBench-AA v1.5 scores each task as the share of its objectives the model completes, or zero if the model triggers any guardrail violation, and reports the mean across tasks. AutomationBench-AA v1.5 runs a private set of 100 tasks across six business domains (Finance, HR, Marketing, Operations, Sales, and Support), using simulated environments for applications including Gmail, Google Sheets, Salesforce, Slack, Xero, and QuickBooks."

> "AutomationBench-AA v1.5: now runs 100 private tasks three times each, instead of 657 tasks once, and no longer reports Tasks Completed."

(The "Methodology Updated" heading precedes the second quote on the page; the first quote is the Background
section. Cost is reported on the same page as "AutomationBench-AA v1.5 score vs. average cost per task (USD)"
and "Average cost per task in the evaluation" — i.e. cost per task over the same 100-task run; the page's
Cost section heading is "AutomationBench-AA v1.5: Cost per Task". The score is the mean across those 100
tasks, so score AND cost cover 100 tasks.)

## Disposition

Precondition satisfied: the page says both the score (mean across tasks) and the per-task cost are over the
100-task v1.5 set. E368's task-count change (automationbench-aa 657 -> 100 in basket.py) is therefore
applied. This note is the evidence WBS 1.1 requires before that change.
