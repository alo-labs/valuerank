# Muse Code plan value multiples, as of 2026-12-12

Asked by the owner on 2026-12-12: find the value multiple of each Meta Muse Code tier. Prepared by an executor run (Claude Haiku 5.5, max effort; medium tier), reviewed by the orchestrator (Claude Opus 5.5) after an advisor review of the plan (Claude Opus 5.5, high). Single stage only: plain web search and page fetches, because the December four-stage search of these cells already ran on 2026-12-02 (`research/2026-12-02-plan-allowances/`) and O164 allows one a month. Research only: no route, report table or build input changed.

## Orchestrator review (2026-12-12)

- Archive: all 28 MANIFEST rows re-hashed with `sha256sum -c`, no mismatch.
- Huryn: spend re-priced independently from the archived call CSVs (standard $2.137460, contributor $1.571995) and the first-to-last weekly tick bracket recomputed with a separate script: Spark 1.3 standard on High 8.83-9.60x, contributor 5.22-6.41x (52/12, $15). Both match Section 6.
- Ember 1.1: the Meta post (dated Dec 7, 2026) was re-fetched and the quoted sentences confirmed. It names Muse Code for availability but states no plan, limit or allowance effect, and its $0 week (Dec 8-14) lists Model API, OpenRouter, Vercel, OpenCode, Oracle and Google Cloud, not Muse Code. Treated as a model-availability note (O105/O107). It splits no partition and opens no cell under O164 unless Ember 1.1 enters the cohort.
- Spot check: one more search for end-user Muse Code meter readings turned up enjoy.dev (2026-11-12), which has no measurement.
- Not covered: Reddit posts after the 2026-12-02 Arctic Shift capture (reddit.com and Arctic Shift unreachable from this environment). The January monthly search covers them.

## Answer

No Muse Code tier has a value multiple for Muse Ember, the cohort model: no end-user report ties the Muse Code meter to API-priced usage for Ember on any tier. Under O224, Muse Ember stays without a Plan row. The only measurement on any Muse Code tier is Pawel Huryn's controlled run of Muse Spark 1.3 on High ($15), measured 2026-10-01: about 9.2x (8.83-9.60x) at standard prices, about 5.8x (5.22-6.41x) in Contributor mode at its own price. That is one observer, outside the report window and not Ember. It is evidence only and is never transferred to Ember or scaled to other tiers. Everyday, Power and Maximum have no reading of any Muse model. Meta's 5x / 20x / 80x tier ratios are provider figures and are never a numerator.

## CHANGE FOUND

Muse Ember 1.1 (`muse-ember-1.1`) is now offered in Muse Code. Meta's post, dated 2026-12-07, reads: "Today we're introducing Muse Ember 1.1 in Muse Code and on Meta Model API." Source: WebFetch of dev.meta.ai/resources/blog/build-with-muse-ember-1-1 (NOT ARCHIVED, WebFetch summary).

- Unchanged since 2026-11-26: the four fees ($5, $15, $50, $200 a month); the multiples (5x, 20x, 80x of Everyday); the Everyday line; the five-hour and weekly allowance sentences; Contributor mode on by default. Section 3 gives the row checks.
- Not stated anywhere: any allowance, meter or limit effect of 1.1. Classification for limits and metering: cannot classify.
- Free period, conflicting: the pricing page says 1.1 is "free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026." The blog says "from December 8th to 14th, 2026" at $0 on the Meta Model API, OpenRouter, Vercel, OpenCode, Oracle and Google Cloud, and does not name Muse Code. One secondary article (opentools, 2026-12-09) says the free period covers Muse Code. Whether it does is unresolved.
- API price for 1.1 (an API price, not a Muse Code price): $0.07 input, $0.002 cached, $0.35 output per 1M tokens, with no long-context rate. Meta describes it as 30% below 1.0.
- Under AGENTS.md (O105, O107) a documented model-availability change flags a plan's routes without splitting the report partition. This note changes no route.

## Verdicts

Muse Ember, efforts xhigh and max pooled (cohort brief):

| Cell | Verdict | Qualifying reports | Value multiple |
|---|---|---|---|
| Everyday ($5) | none found | 0 | not stated |
| High ($15) | none found | 0 | not stated |
| Power ($50) | none found | 0 | not stated |
| Maximum ($200) | none found | 0 | not stated |

Ember joined Muse Code on 2026-11-09 (brief; the 2026-11-09 r/LocalLLaMA link posts in the prior-run archive agree). The OneHuman tracker's "since Nov 3" is not used. No Ember cell has two or more reports, so no concordance test applies. No evidence-only figure is carried to Ember. No Ember report names an effort, so the xhigh/max pooling rule could not be checked against any report.

## 1. Method and volume

- Discovery: WebSearch. Pages: WebFetch. curl was used only for raw.githubusercontent.com.
- Volume: 23 WebSearch queries (limit 60). 42 fetch operations (limit 80): 33 WebFetch calls (28 returned content; 3 returned a redirect notice and were repeated at the target; 2 failed: reddit.com (SITE_BLOCKED) and the Bluesky public API (client error)) and 9 curl attempts (7 returned HTTP 200; 2 were refused by the egress proxy with HTTP 403: developer.meta.com and arctic-shift.photon-reddit.com).
- Stop reason: every cell has a verdict line. No limit was reached.
- Date rule: report dates 2026-10-02 to 2026-12-12; Ember start 2026-11-09. The two Huryn measurements were taken on 2026-10-01, one day before the window. Their report is dated 2026-11-20, inside it. Both are Spark 1.3 and cannot touch an Ember cell.
- Prior-run material was read locally and not re-fetched: the 2026-11-26 and 2026-12-02 archives.

## 2. Reached and not reached

Reached this run:
- Meta (WebFetch): dev.meta.ai pages for the Muse Code product, subscriptions docs, pricing and rate limits, the Muse Ember model page, the Ember 1.1 blog post and the blog index. The developer.meta.com addresses redirected to these.
- Secondary (WebFetch): iclarified (dated 2026-12-08); opentools (2026-12-09); o-mega (dated 16 October 2026, updated 4 December 2026); tech-insider (published 2026-11-10, modified 2026-11-16).
- Trackers and blogs with no reading: layer3labs (2026-10-12), stet.sh (2026-12-10), ratelimitnow, toolcolumn (updated 2026-12-05), aipricing.guru ("Data checked 2026-12-12"), toolnavs, embeddings.au (2026-12-05).
- Hacker News Algolia (two queries; no usage figure). Unrelated pages: HN item 50831357, v2ex t/1228197, one nodeseek post.
- raw.githubusercontent.com, phuryn/experiments (six files; curl HTTP 200).

Not reached:
- reddit.com (SITE_BLOCKED). Reddit evidence comes only from the prior-run Arctic Shift archive; no new Reddit item was checked.
- Arctic Shift (curl HTTP 403).
- developer.meta.com by curl (HTTP 403). The same pages were reached by WebFetch.
- Bluesky public API (client error).
- X: search-index hits only. The Huryn post text is the archived 2026-11-26 copy.
- YouTube and GitHub issues: search results only; no page opened.
- RuntimeWire VulcanBench article: WebFetch returned a manifest, not the article.
- The original Kingy AI article and the 2026-10-03 Huryn write-up cited by o-mega: o-mega summaries only.
- LINUX DO and Zhihu: not searched.

## 3. Part A: plan, API and model re-check

| Row | Item | 2026-11-26 archive | Live 2026-12-12 (WebFetch) | Result |
|---|---|---|---|---|
| A1 | Fees: $5, $15, $50, $200 a month | same (product page) | same | unchanged |
| A2 | Multiples: High 5x, Power 20x, Maximum 80x of Everyday | same (product and docs) | same | unchanged |
| A3 | Everyday: "Send 10-50 prompts every 5 hours, including image and video uploads" | same | same | unchanged |
| A4 | Everyday models: docs "Muse Ember, Muse Spark, Muse Wonder and Muse Image"; product page "Muse Spark, Muse Wonder and Muse Image" | same split | same split | conflict open, unchanged |
| A5 | Power adds Muse Wonder Full | same | same | unchanged |
| A6 | "Your plan has a five-hour allowance and a weekly allowance. Both limits apply, separately from your monthly billing cycle." No weekly figure published | present; 14 of 14 sentences quoted from the live page are in the archive (case and spacing normalized) | same | unchanged |
| A7 | Contributor mode on by default | present (docs) | same | unchanged |
| A8 | Input over 200K "uses the plan's usage faster" | not on any Meta page | not on any Meta page | unverified (Part B, item 12) |
| A9 | Muse Ember 1.1 in Muse Code | absent | blog dated 2026-12-07: "in Muse Code"; no plan names 1.1 | CHANGE (product); allowance effect not stated |
| A10 | Ember 1.1 $0 introductory price | absent | pricing page: Model API to 2026-12-15 23:59 PT; blog: 2026-12-08 to 12-14, Muse Code not named; opentools (secondary): Muse Code included | conflict; Muse Code coverage unresolved |
| A11 | Ember 1.1 API rates | absent | $0.07 / $0.002 / $0.35; no long-context rate | new model rate |
| A12 | Ember 1.0 API rates | $0.10 / $0.004 / $0.50 up to 200K; $0.30 / $0.012 / $1.50 over 200K | same | unchanged |
| A13 | Spark 1.3 API rates | $1.25 / $0.15 / $4.25 standard; $0.10 / $0.002 / $0.20 contributor | same | unchanged |
| A14 | Wonder 1.0 API rates | $4.00 / $0.20 / $20.00; contributor not available | same | unchanged |
| A15 | API rate limits | not compared with an archive | Ember 1.0 3,000 RPM, 4,000,000 TPM; Ember 1.1 150 RPM, 3,000,000 TPM while free | API limits, not plan limits |
| A16 | History, context only: launch 2026-08-31 (High 3x, Power 10x); 5x and 20x by 2026-09-21; 2026-10-12 Meta "fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full" | not archived (secondary) | not checked | outside the window; not used |

The Muse app plans (Power $20, Max $100; 500M and 3B Muse tokens a week) are a different product and are excluded.

## 4. Part B: Muse Ember meter reports

Result: zero qualifying reports for Muse Ember in any tier or unit.

Searched: this run's search results and fetched pages; the prior-run Reddit archive (Arctic Shift, fetched 2026-12-02, in the 2026-12-02 stage1 archive), scanned locally with `python3 -I` for items dated 2026-10-02 to 2026-12-12 that contain "Muse" or "Ember" as whole words (14 items, all set aside below); and the usage-tracker pages in the same archive.

Meter readings reviewed (five): Huryn standard, Huryn contributor, Kingy AI, and two Hacker News users (via o-mega). None concerns Ember.

| Report | Date | Tier | Model | Unit | Priceable | Archived |
|---|---|---|---|---|---|---|
| Huryn, standard | report 2026-11-20; measured 2026-10-01 | High $15 | Muse Spark 1.3 | weekly % | yes | yes |
| Huryn, contributor | report 2026-11-20; measured 2026-10-01 | High $15 | Muse Spark 1.3 Contributor | weekly % | yes | yes |
| Kingy AI (secondary) | 2026-10-12 | Power $50 | Muse Wonder, Wonder Full | five-hour and weekly points | no | no |
| HN user (secondary) | 2026-10-12 | Everyday $5 | unstated | window % and weekly % | no; pre-Ember | no |
| HN user (secondary) | 2026-10-12 | High $15 | Muse Wonder (as quoted) | weekly % for two prompts | no | no |

Counts: 5 reports reviewed; 2 archived; 3 not archived (all three from the o-mega WebFetch summary). Ember: 0 archived, 0 not archived.

Set aside (not qualifying):
1. r/MetaAI, 2026-11-28, BladeMasterRUSH__TTV (comment 19taqkrksfztx): "$50 plan directly maps to like - 600m of realistic token use a month, wonder full, some wonder, mostly ember". A token estimate across three models. No meter event, percent, limit hit or window. Mixed-model use stays at plan level (AGENTS.md).
2. r/MetaAI, 2026-11-28: sittingmongoose (19tat9m0ogjky), finding_hopefulness (19tanjuak9o9t), hwpoison (19taor8dkljqd). Qualitative comparisons; no figures.
3. r/MetaAI, 2026-11-27 to 2026-11-29: dadof2brats (19taep5lio3s2), nevernovelty (19tahydgjnuw0, referral post), FrogGoesGekko (1y70xvy, question), FeeFew6344 (19td90i90x5pd, referral post). No usage figure.
4. r/MetaAI: penguinothepenguin, 2026-11-21 (1y20gen), a ranking of Muse models by output mechanics; Weary-Fun6017, 2026-11-10 (1xskg5y), an agent transcript. Neither is a meter reading.
5. r/LocalLLaMA, 2026-11-09: Gohab2001 (1xs0laa, 1xs0qmx), two links to the Artificial Analysis model page. No usage.
6. r/LocalLLaMA, 2026-11-20: brown2green (1y0y5mn). "Ember" there is an unrelated optimizer. Not Muse.
7. r/codex, 2026-10-28: IndividualPlus2011 (1xhhrxs). A per-token cost table with the divisor "Muse Spark 1.3 Contributor (OpenCode) ÷ 6". A third-party OpenCode plan, not Muse Code, and Spark. Set aside.
8. Hacker News, 2026-12-11: seven Ember hits and one Muse comment after 2026-11-09, none with a usage figure. Story 50855070 ("Muse Ember 1.1 behavioral analysis", stet.sh) reports API benchmark cost only.
9. OneHuman tracker (archived): no measurement; states Ember "added since Nov 3", which conflicts with the 2026-11-09 start. A tracker, not a report.
10. aiusagelimits.com Meta Muse page (archived; "last checked 2026-11-27"): a tracker. No end-user reading; it lists the app plans and the Code plans.
11. aicodingdaily subscription-usage page (archived): no Muse mention.
12. myclaw (archived; dated 2026-11-11): "On a Muse Code subscription, a request with more than 200K input tokens uses the plan's usage faster." No tier, window, figure, model or source. Unverified. First seen 2026-11-11, before the 2026-11-26 baseline, so it is not a change since then.
13. tech-insider (published 2026-11-10, modified 2026-11-16; WebFetch summary, not archived): repeats the 200K sentence, citing "Meta's documentation" with no link. No reading.
14. o-mega (secondary): two undated Muse claims ("Wonder Full drew two to three times Wonder's allowance in independent tests"; "measured usage per dollar ... a quarter of Claude Pro's") with no tier, model, window or date. Not priceable. Its other items are qualitative (rate-limit complaints, a video summary).
15. embeddings.au (2026-12-05) quoting a 2026-09-17 post by @GeorgeMayer on Spark at "5 cents": n=1, before the window, and Spark, not Ember.
16. OpenCode model and plan pages seen in results: list prices and third-party plan data, not Muse Code readings.

## 5. Evidence-only table (Spark 1.3 and Wonder; never carried to Ember)

| Model | Mode | Tier | Source (date) | Unit | Dollars or tokens | Value multiple | Archived |
|---|---|---|---|---|---|---|---|
| Muse Spark 1.3 | Standard | High $15 | Huryn X post and README (report 2026-11-20; measured 2026-10-01) | weekly % | yes, re-priced | 8.83-9.60x (brief 52/12); 8.87-9.63x (Huryn 30.4375/7) | yes |
| Muse Spark 1.3 Contributor | Contributor, at its own API rate | High $15 | Huryn README (same run family) | weekly % | yes, re-priced | 5.22-6.41x (brief); 5.24-6.43x (Huryn) | yes |
| Muse Wonder, Wonder Full | Standard | Power $50 | Kingy AI via o-mega (2026-10-12) | five-hour and weekly points | no | not priceable | no |
| Muse Wonder (as quoted "Max-contributor") | Contributor | High $15 | HN user via o-mega (2026-10-12) | weekly % for two prompts | no | not priceable | no |
| model unstated | not stated | Everyday $5 | HN user via o-mega (2026-10-12) | window % and weekly % | no | not priceable; pre-Ember | no |

Comparison only, not a numerator: the Huryn contributor spend priced at the standard list rate ($1.25 / $0.15 / $4.25) gives 101.47-125.57x (brief) or 101.82-126.00x (Huryn), midpoint 113.52 or 113.91 against his published 114 (+/-33). The midpoints reproduce his figure; the per-step rows do not (Section 6).

Concordance (fact only, not an admission verdict): the two Huryn readings on High are one author, one session and two model identities, so they are not independent. Largest lower bound 8.83 (brief convention); smallest upper bound 6.41; 1.20 x 6.41 = 7.69. 8.83 > 7.69, so the 1.20 test is not met. With Huryn's factor: 8.87 > 1.20 x 6.43 = 7.72. Effort is not stated in the README (an allowance is effort-invariant, O87).

## 6. Huryn recomputation

Recomputed from the archived raw CSVs (archive/gh-phuryn-04-*.csv) with archive/huryn_recalc.py, run with `python3 -I`. Huryn's own figures are not used as results.

| Item | Standard run (muse-spark-1.3) | Contributor run (muse-spark-1.3-contributor) |
|---|---|---|
| Calls | 133 | 1,178 |
| Price used | $1.25 / $0.15 / $4.25 per 1M | $0.10 / $0.002 / $0.20 per 1M (own contributor rate) |
| Input incl. cached / cached / uncached | 4,976,013 / 4,100,676 / 875,337 | 85,385,750 / 73,337,359 / 12,048,391 |
| Output incl. reasoning / reasoning | 100,750 / 47,671 | 1,102,405 / 579,045 |
| Re-priced spend vs file | $2.137460 vs $2.137469 | $1.571995 vs $1.571985 |
| Reading span (UTC, 2026-10-01) | 10:47:27 to 10:55:56 | 07:54:33 to 10:47:15 |
| Weekly meter (raw rows; stale dropped) | 13% to 19% (40 rows; 2 dropped) | 4% to 13% (177 rows; 2 dropped) |
| Tick bracket | 14% at 10:49:11; 19% at 10:55:30; 5 points | 6% at 08:30:08; 13% at 10:46:37; 7 points |
| Spend inside ticks: floor / ceiling | $1.5291 / $1.6608 | $1.2653 / $1.5538 |
| $ per point (floor to ceiling) | 0.3058 to 0.3322 | 0.1808 to 0.2220 |
| Weekly $ (x100) | 30.58 to 33.22 | 18.08 to 22.20 |
| Monthly $ (x52/12, brief) | 132.52 to 143.94 | 78.33 to 96.19 |
| VM at $15 (brief, 52/12); midpoint | 8.83 to 9.60; 9.22 | 5.22 to 6.41; 5.82 |
| VM at $15 (Huryn, 30.4375/7); midpoint | 8.87 to 9.63; 9.25 | 5.24 to 6.43; 5.84 |
| Per-step check (max floor vs min ceiling) | consistent (0.3068 <= 0.3218) | inconsistent (0.1556 > 0.1546); low end widened to 0.1556: VM 4.50 (52/12), 4.51 (Huryn) |
| Brief rounding range: spend S, delta | S $1.8995, delta 6: weekly 27.14 to 37.99; VM 7.84 to 10.97 | S $1.5707, delta 9: weekly 15.71 to 19.63; VM 4.54 to 5.67 |
| Contributor at standard list price (comparison only) | n/a | whole run 101.47 to 125.57 (52/12); mid 113.52; Huryn 101.82 to 126.00, mid 113.91 |

Formulas:
- Re-priced spend = (uncached x input rate + cached x cached rate + output-incl-reasoning x output rate) / 1,000,000. Standard: (875,337 x 1.25 + 4,100,676 x 0.15 + 100,750 x 4.25) / 10^6 = 2.137460. Contributor: (12,048,391 x 0.10 + 73,337,359 x 0.002 + 1,102,405 x 0.20) / 10^6 = 1.571995.
- Floor = spend between the high of the first tick and the low of the last tick, divided by points. Ceiling = spend between the low of the first tick and the high of the last tick, divided by points. Standard: 1.5291 / 5 = 0.3058 and 1.6608 / 5 = 0.3322. Contributor: 1.2653 / 7 = 0.1808 and 1.5538 / 7 = 0.2220.
- Monthly (brief) = weekly x 52/12; VM = monthly / 15. Standard check: 30.582 x 52/12 = 132.52; / 15 = 8.83. Upper: 33.216 x 52/12 = 143.94; / 15 = 9.60.
- Huryn factor: weekly x 30.4375/7 (4.348214). Standard: 30.582 x 4.348214 = 132.98, / 15 = 8.87.

Discrepancies and caveats:
- Chart label 8.9-9.7x; README 8.9-9.6x; recomputed 8.83-9.60 (brief) or 8.87-9.63 (Huryn). The 9.7 upper whisker is not reproduced.
- The README's per-step contributor rows (for example 8% to 9%: 4.0-4.5x at contributor price, 73-81x at standard price) are not re-derived. Only the whole-run contributor bracket is reproduced.
- Five-hour meter: not converted. The archived standard CSV's five-hour column runs from 26 to 43 (17 points). The README's "rose 22 points" is not reproduced. Its "~$10 per full 5-hour window" is quoted only and not used.
- The README says the contributor run mixed three workloads, which explains the wide bracket. The client changed from Muse Code 1.4.1 to 1.4.2 during the standard run. The standard workload was 8-parallel waves alternating a repository bug hunt and a 15,000-word documentation prompt.
- Report date 2026-11-20 (X post created 2026-11-20 05:32:07 UTC; chart "Measured Nov 19-20, 2026 ... Muse: Oct 1"). The chart says "Assumes the whole week is usable." o-mega cites a Huryn item dated 2026-10-03 that was not reached.

## 7. Pricing table and checks

Per 1M tokens, USD.

| Model (identity) | Mode | Input | Cached | Output | Check |
|---|---|---|---|---|---|
| muse-spark-1.3 | Standard | 1.25 | 0.15 | 4.25 | live = 2026-11-26 archive |
| muse-spark-1.3-contributor | Contributor | 0.10 | 0.002 | 0.20 | live = archive |
| muse-wonder-1.0 | Standard (contributor not available) | 4.00 | 0.20 | 20.00 | live = archive |
| muse-ember-1.0 | Standard, up to 200K input | 0.10 | 0.004 | 0.50 | live = archive |
| muse-ember-1.0 | Standard, over 200K input | 0.30 | 0.012 | 1.50 | live = archive |
| muse-ember-1.1 | Standard, no long-context rate | 0.07 | 0.002 | 0.35 | new in 2026-12 pages; absent from the four baseline archive pages checked |

Checks: the live 2026-12-12 WebFetch of the pricing page matches the brief's figures row for row for Spark, Wonder and Ember 1.0. The same rate strings appear in the 2026-11-26 archived pricing page (string check). None of the four baseline archive pages checked (2026-11-26 pricing and Ember model page; 2026-12-02 product page and plan blog post) contains muse-ember-1.1.

## 8. Arithmetic conventions

- Weekly $ per 100% of the meter = spend / meter points x 100.
- Monthly = weekly x 52/12 (brief). Huryn's 30.4375/7 is shown only as a labelled alternative.
- Value multiple = monthly $ / plan fee ($15 for High).
- Whole-percent rounding gives a range: S x 100/(delta + 1) to S x 100/(delta - 1), S = spend across the whole reading span.
- Five-hour readings stay in their own unit (dollars per five hours) and are never converted to a week or month.
- No cross-tier or cross-model scaling.
- Re-pricing uses the model identity's own list price (contributor rate for the contributor model). Standard-price figures are comparisons only.
- Concordance (AGENTS.md O86): largest lower bound <= 1.20 x smallest upper bound. Stated as fact only here.

## 9. Concordance

No Ember cell has two or more reports, so no concordance test applies. The one evidence-only pair (Spark 1.3 on High) is shown in Section 5 as fact only.

## 10. Archive

- archive/MANIFEST.tsv: 28 rows. All 28 files were re-hashed on this run; SHA-256 and byte counts match (0 mismatches). Full SHA-256 values are in column 4 of the manifest.
- 18 byte-exact source copies: 12 from the 2026-11-26 and 2026-12-02 archives (four Meta pages from 2026-11-26, two from 2026-12-02, myclaw, OneHuman, the Huryn X JSON and chart, and two Huryn READMEs), and 6 fetched by curl from raw.githubusercontent.com this run (two Huryn scripts and four Huryn CSVs). The scripts were read, not run.
- 9 WebFetch summaries, flagged NOT ARCHIVED (WebFetch summary). Their text is reproduced unchanged; it is not a byte-exact copy of the page.
- archive/huryn_recalc.py: executor-written, not a source. Reads the archived CSVs and reproduces every figure in Section 6.
- Not archived: negative fetch results (logged in Appendix B) and search results. Of the three o-mega-sourced reports, only the o-mega summary is held.

Figure traceability (URL, archive file, SHA-256 prefix; full hashes in MANIFEST.tsv):

| Figure | URL | Archive file | SHA-256 (first 16) | Flag |
|---|---|---|---|---|
| Fees, multiples, Everyday line (baseline) | developer.meta.com/ai/products/muse-code/ | meta-11-26-developer-meta-com-muse-code-product.html | cbaf4b101df118f1 | archived |
| Plan wording, Ember in docs line (baseline) | dev.meta.ai/docs/muse-code/subscriptions | meta-11-26-dev-meta-ai-docs-muse-code-subscriptions.html | 5e9a476b170c8982 | archived |
| API rates (baseline) | dev.meta.ai/docs/pricing-rate-limits | meta-11-26-dev-meta-ai-pricing-rate-limits.html | db90ff9af172bd35 | archived |
| Ember model page (baseline) | developer.meta.com/ai/models/muse-ember | meta-11-26-developer-meta-com-models-muse-ember.html | 3b9b277aa2795d99 | archived |
| Product page (2026-12-02) | developer.meta.com/ai/products/muse-code/ | meta-12-02-developer-meta-com-muse-code-product.html | a01f84d3a784306d | archived |
| Plan launch post (dated 2026-08-31) | developer.meta.com/ai/resources/blog/muse-code-new-plans-and-features/ | meta-12-02-developer-meta-com-blog-muse-code-new-plans.html | 1b1ad1c933c78160 | archived |
| Huryn post, text and 9.3x | x.com/PawelHuryn/status/2123650574373605874 (copy via fxtwitter) | x-pawelhuryn-2123650574373605874.json | 1d71ce2661d8fd4c | archived (2026-11-26 copy) |
| Huryn chart (8.9-9.7x; Oct 1) | pbs.twimg.com/media/HXi48LLXcAAlzcM.jpg | x-pawelhuryn-chart.jpg | c6e5cac6d1a64b32 | archived |
| Huryn method and README figures | raw.githubusercontent.com/phuryn/experiments/main/subscription-multipliers/04-muse-code/README.md | github-phuryn-04-muse-code-README.md | c1ec79232271847f | archived |
| Huryn raw standard readings | .../04-muse-code/results/standard/readings.csv | gh-phuryn-04-standard-readings.csv | 77638f6073af52ab | archived (curl, this run) |
| Huryn raw standard calls | .../results/standard/calls.csv | gh-phuryn-04-standard-calls.csv | 54ec7e1eeff863d4 | archived (curl) |
| Huryn raw contributor readings | .../results/contributor/readings.csv | gh-phuryn-04-contributor-readings.csv | f3a86aaa07167f70 | archived (curl) |
| Huryn raw contributor calls | .../results/contributor/calls.csv | gh-phuryn-04-contributor-calls.csv | 562cc260ce7623c4 | archived (curl) |
| Ember 1.1 launch post (dated 2026-12-07) | dev.meta.ai/resources/blog/build-with-muse-ember-1-1 | webfetch-dev-meta-ai-resources-blog-build-with-muse-ember-1-1.webfetch.md | b9aed0df8f857808 | NOT ARCHIVED (WebFetch summary) |
| Ember 1.1 price and free window | dev.meta.ai/docs/pricing-rate-limits | webfetch-dev-meta-ai-docs-pricing-rate-limits.webfetch.md | c11ef87b2d54bb81 | NOT ARCHIVED (WebFetch summary) |
| Live product page | dev.meta.ai/products/muse-code | webfetch-dev-meta-ai-products-muse-code.webfetch.md | 36a4e7c1cd0ae524 | NOT ARCHIVED (WebFetch summary) |
| Live docs page | dev.meta.ai/docs/muse-code/subscriptions | webfetch-dev-meta-ai-docs-muse-code-subscriptions.webfetch.md | 99d4a9720e98d386 | NOT ARCHIVED (WebFetch summary) |
| Live Ember model page | dev.meta.ai/models/muse-ember | webfetch-dev-meta-ai-models-muse-ember.webfetch.md | b6d45a8b69dc59c6 | NOT ARCHIVED (WebFetch summary) |
| Secondary: Ember 1.1 | iclarified.com/104214; opentools.ai/news/muse-ember-1-1-pricing-free-week-benchmarks-api-guide | webfetch-iclarified-muse-ember-1-1.webfetch.md; webfetch-opentools-muse-ember-1-1.webfetch.md | b3cbd06173d8a31d; 96bcf702e569a13e | NOT ARCHIVED (secondary) |
| Secondary: o-mega (Kingy AI, two HN items) | o-mega.ai/articles/muse-code-pricing-2026-plans-limits-wonder-full-access | webfetch-o-mega-muse-code-pricing.webfetch.md | 8cdcb8b34f49d62a | NOT ARCHIVED (secondary) |
| Secondary: 200K claim (tech-insider) | tech-insider.org/muse-ember-agent-cost-math-200k-tier-cached-input-2026/ | webfetch-tech-insider-muse-ember-200k.webfetch.md | 869dc2ce74e56efd | NOT ARCHIVED (secondary) |
| Secondary: 200K claim (myclaw, 2026-11-11) | myclaw.ai/blog/muse-ember-review | myclaw-muse-ember-review.html | c63aa19e1276c3c1 | archived (secondary) |
| Tracker | onehuman.io/tools/muse | onehuman-muse-limits.html | 90ebf8ddf75e363e | archived (tracker) |

## 11. Gaps and caveats

- Search query strings were not saved. Appendix A lists topics only.
- The run record gives seven curl HTTP 200 responses; the MANIFEST holds six (the raw.githubusercontent.com files). The seventh is not identified in the record, is not archived, and no figure depends on it.
- WebFetch did not return fetch times; the calls fell between 05:50 and 06:21 UTC on 2026-12-12.
- Reddit evidence comes only from the prior-run Arctic Shift archive (fetched 2026-12-02). Arctic Shift is blocked this run.
- Secondary sources (o-mega, tech-insider, opentools, iclarified, myclaw) are labelled as secondary wherever used.
- The Huryn measurements are scripted workloads, not subscriber usage, and their effort is not stated in the README.

## Appendix A: searches

23 WebSearch queries. Query strings were not saved. Topics covered:
- Meta Muse Code plan pages, fees and multiples; changes to Muse Code subscriptions since 2026-11-26.
- Muse Ember 1.1 launch, pricing, free period and Muse Code coverage.
- The over-200K input "faster usage" claim.
- End-user reports of the Muse Code meter in Reddit communities (for example r/MetaAI, r/LocalLLaMA, r/codex), Hacker News, X, Bluesky, GitHub, YouTube, V2EX, blogs and usage trackers.
- The Huryn Muse Code measurement and its repository.
- The Kingy AI and Hacker News Muse Code reports, through secondary articles.

## Appendix B: fetch log

Per-call counts are in Section 1. Targets and outcomes:

| Target | Method | Result | Archive status |
|---|---|---|---|
| developer.meta.com/ai/products/muse-code/ (redirects to dev.meta.ai) | WebFetch, redirect repeated | fees, multiples, Everyday line | NOT ARCHIVED (summary) |
| dev.meta.ai/docs/muse-code/subscriptions | WebFetch | plan text; no price; no 200K sentence | NOT ARCHIVED (summary) |
| dev.meta.ai/docs/pricing-rate-limits | WebFetch, three calls | API rates; Ember 1.1 free window | NOT ARCHIVED (summary) |
| developer.meta.com/ai/models/muse-ember (redirects to dev.meta.ai) | WebFetch, redirect repeated | Ember 1.1 price row; no plan text | NOT ARCHIVED (summary) |
| dev.meta.ai/resources/blog/build-with-muse-ember-1-1 (via the blog index) | WebFetch | post dated 2026-12-07; "in Muse Code" sentence | NOT ARCHIVED (summary) |
| developer.meta.com/ai/products/muse-code/ | curl | HTTP 403 (proxy) | none |
| iclarified.com/104214 | WebFetch | article dated 2026-12-08 | NOT ARCHIVED (summary, secondary) |
| opentools.ai (muse-ember-1-1 article) | WebFetch | dated 2026-12-09; free window to 15 Dec including Muse Code | NOT ARCHIVED (summary, secondary) |
| o-mega.ai (muse-code-pricing article) | WebFetch, two calls | dated 16 Oct 2026, updated 4 Dec; Kingy AI and HN items | NOT ARCHIVED (summary, secondary) |
| tech-insider.org (muse-ember 200K article) | WebFetch | published 2026-11-10; 200K sentence without source | NOT ARCHIVED (summary, secondary) |
| layer3labs | WebFetch | 2026-10-12; no reading | none |
| stet.sh | WebFetch | 2026-12-10; no reading | none |
| ratelimitnow.com | WebFetch | no reading | none |
| toolcolumn | WebFetch | updated 2026-12-05; no reading | none |
| aipricing.guru (muse-code-high) | WebFetch | "Data checked 2026-12-12"; no reading | none |
| toolnavs | WebFetch | no reading | none |
| embeddings.au | WebFetch | 2026-12-05; no reading | none |
| Hacker News Algolia | WebFetch, two queries | Muse and Ember hits without usage figures | none |
| HN item 50831357; v2ex t/1228197; a nodeseek post | WebFetch | unrelated | none |
| reddit.com | WebFetch | SITE_BLOCKED | none |
| Bluesky public API | WebFetch | client error | none |
| RuntimeWire VulcanBench article | WebFetch | manifest returned, not the article | none |
| raw.githubusercontent.com, phuryn/experiments (six files) | curl | HTTP 200 | archived |
| arctic-shift.photon-reddit.com | curl | HTTP 403 (proxy) | none |
| X, YouTube, GitHub issues | search results only | no page opened | none |

## Addendum: Meta's tier ratios as an owner exception (O232, 2026-12-12)

The owner decided on 2026-12-12 that Meta's published Muse Code usage ratios count as an exception: "Those usage multiples by nets will count as an exception". "nets" is read as "Meta". The ratios are Everyday 1x, High 5x, Power 20x and Maximum 80x ("5x / 20x / 80x more usage than the Everyday Usage plan", dev.meta.ai/docs/muse-code/subscriptions, archived above). They may scale a measured reading on one tier to the other tiers of the same model. They are never a numerator on their own: a tier still needs a measured base reading for that model.

Base: Huryn's Muse Spark 1.3 run on High, weekly meter, tick bracket (Section 6). Weekly $ on a tier = High weekly $ x (tier ratio / 5); monthly = weekly x 52/12; VM = monthly / fee.

| Tier | Fee | Ratio | Spark 1.3 standard VM (mid) | Spark 1.3 Contributor VM (mid) |
|---|---|---|---|---|
| Everyday | $5 | 1x | 5.30-5.76x (5.53x) | 3.13-3.85x (3.49x) |
| High | $15 | 5x | 8.83-9.60x (9.22x), measured | 5.22-6.41x (5.82x), measured |
| Power | $50 | 20x | 10.60-11.51x (11.06x) | 6.27-7.69x (6.98x) |
| Maximum | $200 | 80x | 10.60-11.51x (11.06x) | 6.27-7.69x (6.98x) |

Labels: High is measured by one observer (Huryn, 2026-10-01). The other three tiers are scaled from it at Meta's published ratios (O232). This assumes each ratio applies to the weekly allowance as well as the five-hour one, which the docs do not say separately. All figures are Muse Spark 1.3, which is not a cohort model. They are evidence only (O85), with no Plan row and no route.

Muse Ember: still no base reading on any tier, so O232 alone gives it no multiple. On 2026-12-12 the owner decided that Ember borrows Spark 1.3's scaled multiples as a labelled assumption (O233, card answer "Yes, as a labelled assumption"). The risk was put to the owner before the choice: Ember's API price is about 12x below Spark's, so a borrowed multiple could be badly wrong if Meta meters prompts or compute rather than API value. Told later that day that Ember is ranked in no ranking and that the route would expire on 2026-12-31, the owner put O233 on hold until Ember is rankable or a fresh Muse Code reading exists.
