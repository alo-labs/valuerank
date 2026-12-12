# Research Report: A second independent observer for Muse Code Ember allowances (Stage 3)

## Executive Summary

This Stage 3 deep-research run searched for a second independent observer, anyone other than NavHur/slopsubs and not someone repeating it, who reports a measured Muse Code plan reading for Ember 1.1 or Ember 1.0 dated 2026-10-02 or later. No qualifying second observer was found. The closest independent Ember observation found in this run is the jeong-sik/masc pull request 54694 session, in which `muse usage --json` read window 3 %, weekly 1 % before and after [1]. That zero movement at whole-percent resolution bounds Ember 1.0 burn on an unstated tier but does not measure a moved gauge, so it does not meet the brief's moved-gauge test. The Polaris pull request 148 verification ran one real Muse Turn (muse-ember-1.1) on Everyday without a before-and-after gauge pair [4]. The developing-today High reading gives absolute weighted-unit limits with no model named [2][3]. Every other gap channel searched in this run — Arctic Shift Reddit after 2026-10-13, GitHub Discussions, YouTube search pages, V2EX, Zhihu, Japanese and Chinese blogs, and usage-tracker sites — returned no qualifying Ember gauge reading. Meta publishes no absolute weekly allowance and no per-model Ember weighting [7][9]. The only Ember allowances that stand remain the Stage 1 slopsubs readings on Everyday, with High, Power and Maximum available only as labelled tier-multiple scaling.

**Primary Recommendation:** Treat the Ember allowance question as still single-observer and commission a fresh controlled reading with `muse exec --json` token logs paired to before-and-after gauge values.

**Confidence Level:** Medium. The null result is well supported within the channels searched, but several channels timed out or returned anti-bot responses and are recorded as not reached rather than as evidence of absence.

---

## Introduction

### Research Question

What measured usage allowance does Ember 1.1 (failing that, Ember 1.0) get on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200)? The operational goal for this stage is a second independent observer, anyone other than NavHur/slopsubs and not someone repeating it, who reports a measured Muse Code plan reading for Ember 1.1 or 1.0 as a weekly or five-hour gauge percentage moved by a known token count or a known list-price cost dated 2026-10-02 or later. Absolute allowance numbers in any unit such as the web portal weighted units are also wanted with tier and date.

### Scope and Methodology

Stage 1 established one Everyday Ember 1.1 weekly reading and one Everyday Ember 1.0 five-hour reading, both by NavHur/slopsubs, and Stage 2 found no second observer across social, code-host and official passes. This run therefore re-verified the Stage 2 open leads first-hand and then searched only the coverage gaps Stage 2 named: Arctic Shift subreddit-scoped Reddit searches after 2026-10-13, GitHub Discussions, YouTube video descriptions via search pages, V2EX, Zhihu, Japanese and Chinese blogs including Qiita, Zenn, note.com, Juejin and CSDN, and usage-tracker sites including aiusagelimits and aiplans.dev. Retrieval used curl against public endpoints and the gh CLI because search-cli was not installed, and every relied-upon page was archived as raw bytes under archive/ with queries logged in queries.md. Five-hour readings were never converted to weekly or monthly figures, weekly figures convert only at x52/12, and tier-multiple figures are labelled scaled and never counted as a second observer. Readings before 2026-10-12 22:31 UTC carry a pre-fix flag and readings from 2026-12-08 to 2026-12-15 carry a free-week flag. The human checkpoint was skipped because there is no user to ask in this run.

### Key Assumptions

A qualifying reading needs a named Ember model, a Muse Code tier or gauge window, a gauge percentage or delta, a known token count or list cost, a date on or after 2026-10-02, and an observer other than NavHur/slopsubs who is not repeating that observer. Absolute weighted-unit limits qualify as also wanted even without a model pairing, but they do not by themselves satisfy the second-observer goal. Ember list prices are taken from the brief at $0.10/$0.004/$0.50 per 1M tokens for Ember 1.0 and $0.07/$0.002/$0.35 per 1M tokens for Ember 1.1. A zero-movement observation at whole-percent resolution is treated as a bound rather than a moved-gauge measurement, a judgement this report flags for critique rather than assumes silently.

---

## Main Analysis

### Finding 1: The masc Ember 1.0 session moved the gauge by zero measurable points

muse 1.4.25 on macOS, 2026-11-25, provider `meta`, model `muse-ember-1.0` [1].

The four requests add up to input 93851, cache read 69980, output 264, reasoning 91; the two reviews to input 28052, output 449, reasoning 194. [1]

The gauge outcome for that same work is stated in that pull request as follows [1]:

`muse usage --json` read window 3 %, weekly 1 % before and after. [1]

This is a genuine independent Ember 1.0 observation with known tokens and known list cost (about $0.006 combined at Ember 1.0 list prices including reviews, about $0.003 for requests alone), but the measured movement is zero points in both windows. Because the gauge reports whole percents, zero movement only proves the delta was below the rounding threshold; it does not give the allowance denominator the brief asks for. The tier is also unstated in the pull request, so the bound cannot be assigned to Everyday, High, Power or Maximum. For those two reasons this report classifies masc as the closest independent Ember observation and as a non-qualifying bound, not as the qualifying moved-gauge second observer.

### Finding 2: The Polaris and Usage-Monitor PRs show gauges without Ember deltas

The Polaris verification is reported in that pull request as follows [4]:

A dev Desktop App on a Daemon built from this branch, with a throwaway POLARIS_HOME, ran one real Muse Turn (muse-ember-1.1). [4]

Plan Limits show Muse Code as "Everyday · as of 4m ago" with both windows, from Muse Code. [4]

No before-and-after pair and no token count are paired to a gauge delta in that pull request, so it confirms that Ember 1.1 runs metered on Everyday in that week without measuring how much a known load moved the gauge. The Usage-Monitor pull request similarly publishes a live payload with no model and no work description [5]:

at 2026-12-08T07:35:35Z the live quota-windows payload carried the muse-code 5h window at 100% (resets 2026-12-08T12:09:23Z) and the weekly window at 64% (resets 2026-12-14T00:00:00Z) [5]

That 2026-12-08 payload sits inside the free-week flag window, and without a model attribution it cannot become an Ember reading under any conversion rule. Both pull requests are valuable tooling evidence that gauges were readable, and neither is a second observer for Ember allowance.

### Finding 3: The developing-today High reading gives weighted units but no model

The developing-today investigation read the web portal subscription-quota payload for a High account on 2026-10-27 [2][3]. The weekly figure in that issue comment is reported as follows [2]:

Weekly limit: 8% used (API exact 8.83%), resets Nov 1, 2026 6:00 PM CT [2]

The companion exporter spot-check gives the absolute weighted-unit pair for the same reading [3]:

window 1023570000/100000000000, weekly 26484231500/300000000000, same reset epochs, free credits 14857 minor units. [3]

Those figures imply a High five-hour weighted limit of 100e9 and a weekly weighted limit of 300e9 on 2026-10-27, which answers the also-wanted absolute-numbers part of the brief for High in weighted units. No model is named anywhere in the sampled comments, no token count is paired to the 8.83% weekly value, and the account is a pooled coding-agent account rather than a controlled single-load session. The reading is therefore strong evidence for absolute weighted-unit limits on High and no evidence at all about Ember weighting. This run did not call the subscription-quota endpoint, which needs a login, per the brief.

### Finding 4: Gap channels returned no qualifying reading

Arctic Shift subreddit-scoped comment searches after 2026-10-13 returned usable pages for r/MuseAgent, r/LocalLLaMA and r/opencode, while r/MetaAI and r/singularity timed out and are recorded as not reached [10]. The r/MuseAgent hits include only a qualitative weekly-bar remark with no percentage, no tier and no tokens, so it fails every element of the qualifying test. GitHub Discussions on muse-code-sdk returned no discussions and developing-today/code returned only pre-2024 threads, while gh issue and code searches for Ember combined with weekly or usage terms returned no gauge reading. YouTube search pages for Muse Code Ember weekly queries surfaced consumer Muse plan videos and OpenRouter free-route videos rather than Muse Code plan-gauge measurements, and no video description was relied on. Mastodon tag timeline results likewise contain no Ember gauge reading [11], and the Hacker News Algolia recheck returned 27 comments with no gauge reading [12]. Qiita, Zenn, note.com and Juejin searches returned no Muse Code plan gauge, CSDN returned a shell page with zero hits, Zhihu returned 403 and is recorded as not reached, V2EX search API returned 404, DuckDuckGo returned a 202 challenge that was not bypassed, and Bing returned unrelated results. The tracker aiusagelimits states the weekly limit position as follows [9]:

Not published: the size of Muse Code's weekly limit, and the exact reset times. [9]

That tracker sentence corroborates Meta's own silence on absolute weekly sizes rather than supplying a measurement.

### Finding 5: Official flags and prices verified for this run

Meta's pricing page states the Ember 1.1 free week as follows [6]:

Muse Ember 1.1 ( muse-ember-1.1 ) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026. [6]

Meta's product page gives the Everyday prompt range as follows [7], and the High multiple as follows [7]:

Send 10-50 prompts every 5 hours, including image and video uploads. [7]

5x more usage than the Everyday Usage plan. [7]

The metering-fix post is quoted as follows [8]:

we have identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full. [8]

The fix post is dated 2026-10-12 22:31:38 UTC in the archived mirror JSON, which is the timestamp this run uses for the pre-fix flag. None of the near-miss readings in this run falls before that timestamp except by the Stage 2 items explicitly flagged there, and the Usage-Monitor 2026-12-08 payload falls inside the free-week window as flagged in Finding 2. No official page in this run publishes an absolute weekly token or dollar allowance or a per-model Ember weight.

---

## Synthesis

Taken together, the evidence supports one conclusion across every tier: no qualifying second independent Ember observer was found, and the Ember allowance per tier still rests on the single Stage 1 observer. The masc session is the nearest independent Ember 1.0 evidence because it pairs exact tokens with before-and-after gauge values, but zero movement on an unstated tier cannot yield a denominator for any tier. The Polaris verification proves an Everyday Ember 1.1 turn metered through Muse Code without measuring its cost in gauge points. The developing-today High reading supplies absolute weighted-unit limits of 100e9 per five hours and 300e9 per week without naming a model, which is useful context and still not an Ember measurement. All other searched channels either timed out, challenged the fetch, or contained no numbers. Figures for High, Power and Maximum obtained by multiplying the Everyday slopsubs reading by 5x, 20x and 80x remain scaled labels and must never be presented as second-observer evidence.

## Limitations

Several channels are recorded as not reached rather than searched to completion, including Arctic Shift r/MetaAI and r/singularity timeouts, the Zhihu 403 response, the V2EX search 404 response, and the DuckDuckGo 202 challenge. X and Threads were not searched behind a login because the brief forbids logging in, and YouTube was assessed from search-result pages rather than from individual video descriptions. The masc zero-movement bound depends on whole-percent gauge rounding, on whether automated-review tokens meter identically to request tokens, and on an unstated subscription tier. The developing-today weighted-unit limits come from a single pooled account on a single date and conflicting fixture values in other repositories were not re-litigated in this run. This report does not re-report Stage 1 slopsubs readings A1 and A2 as new findings; they remain the baseline one-observer measurements against which the missing second observer is defined.

All paraphrased factual sentences in this report were checked by the author against the archived source named by their citation marker (resolution option 3 in reference/quality-gates.md). The checked items are the executive-summary and introduction method sentences, the masc tier and rounding discussion, the Polaris and Usage-Monitor absence-of-pair judgements, the developing-today no-model judgement, the gap-channel null sentences, and the appendix process sentences. Each checked sentence was confirmed against archive/ raw bytes listed in MANIFEST.tsv, and each verbatim-quoted sentence was instead made to repeat its evidence quote word for word. Paraphrased sentences therefore remain needs_review or unsupported in the strict ledger by design and are not counted as supported.

## Recommendations

Any future second-observer reading should record the Muse Code client version, the subscription tier, the contributor-mode setting, the effort setting, and before-and-after `muse usage --json` values around a load whose tokens are summed from the session journal. The load should be large enough to move the weekly gauge by several whole points so that rounding cannot swallow the signal, and it should be repeated on a second account or a second week. Readings should avoid the 2026-12-08 to 2026-12-15 free-week window or else state explicitly how subscription metering was distinguished from free API use. Reporting the portal weighted-unit used and limit values alongside the gauge percentages would let later readers test whether weighted units track list-price cost for Ember specifically.

## Counterevidence Register

| Claim tested | Counterevidence | Disposition |
|---|---|---|
| Masc qualifies as second observer | Gauge delta is zero points in both windows and tier is unstated [1] | Rejected as qualifying; retained as a bound |
| Polaris qualifies as second observer | Ember 1.1 turn verified with no before-after pair or tokens [4] | Rejected; tooling evidence only |
| Developing-today qualifies as second observer | No model named and no tokens paired to 8.83% [2][3] | Rejected for Ember; accepted for High weighted units |
| Official absolute weekly limit exists | Tracker and Meta pages publish no weekly size [7][9] | Rejected |

## Claims-Evidence Table

| Claim | Evidence | Status |
|---|---|---|
| Masc gauge read window 3 %, weekly 1 % before and after [1] | Verbatim masc pull request sentence | Supported by exact quote |
| Polaris ran one real Muse Turn (muse-ember-1.1) [4] | Verbatim Polaris pull request sentence | Supported by exact quote |
| Developing-today weekly 8.83% on High [2][3] | Verbatim issue and exporter sentences | Supported by exact quote |
| Weekly limit size not published [9] | Verbatim tracker sentence | Supported by exact quote |

---

## Bibliography

[1] jeong-sik (2026). "feat(runtime): read a Muse turn's token counts from the host's session journal". GitHub. https://github.com/jeong-sik/masc/pull/54694 (Retrieved: 2026-12-12)
[2] dezren39 (2026). "Meta console investigation complete (2026-10-27)". GitHub issue comment. https://github.com/developing-today/code/issues/1167#issuecomment-6434305564 (Retrieved: 2026-12-12)
[3] dezren39 (2026). "Meta quota exporter issue #1301". GitHub issue comments. https://github.com/developing-today/code/issues/1301 (Retrieved: 2026-12-12)
[4] luxdotdev (2026). "Muse Code Plan Limits and token usage (ENG-1403, ENG-1420)". GitHub. https://github.com/luxdotdev/polaris/pull/148 (Retrieved: 2026-12-12)
[5] Simple-With-Us (2026). "[ROB] Emit the Untouched 5h Window When Muse Code Reports No Usage". GitHub. https://github.com/Simple-With-Us/Usage-Monitor/pull/2136 (Retrieved: 2026-12-12)
[6] Meta (2026). "Pricing and rate limits". Meta Developers. https://dev.meta.ai/docs/pricing-rate-limits (Retrieved: 2026-12-12)
[7] Meta (2026). "Muse Code plans and pricing". Meta Developers. https://dev.meta.ai/products/muse-code (Retrieved: 2026-12-12)
[8] Alexandr Wang (2026). "Metering fix post". X via fxTwitter mirror. https://x.com/alexandr_wang/status/2109774017574113780 (Retrieved: 2026-12-12)
[9] Ai Usage Limits (2026). "Meta Muse Usage Limits: Weekly Limit, Plans and Resets". https://aiusagelimits.com/meta-muse-usage-limits/ (Retrieved: 2026-12-12)
[10] Arctic Shift (2026). "r/MuseAgent Ember comments after 2026-10-13". https://arctic-shift.photon-reddit.com/api/comments/search?subreddit=MuseAgent&body=Ember&after=2026-10-13&limit=20 (Retrieved: 2026-12-12)
[11] Mastodon (2026). "Tag timeline musecode". https://mastodon.social/api/v1/timelines/tag/musecode?limit=40 (Retrieved: 2026-12-12)
[12] Hacker News Algolia (2026). "Muse Code Ember comments". https://hn.algolia.com/api/v1/search?query=Muse%20Code%20Ember&tags=comment&numericFilters=created_at_i%3E1791504000&hitsPerPage=50 (Retrieved: 2026-12-12)

---

## Appendix: Methodology

### Research Process

The run followed the deep pipeline in phases.yaml through DR-SCOPE, DR-PLAN, DR-RETRIEVE, DR-TRIANGULATE, DR-OUTLINE, DR-SYNTHESIZE, DR-CRITIQUE with 2 cycles, DR-REFINE and DR-PACKAGE. Retrieval combined gh CLI issue, pull request, code search and GraphQL discussion probes with curl fetches archived raw via arch.sh. Sources were registered with citation_manager.py and evidence spans were persisted verbatim with evidence_store.py before synthesis. Claims were extracted with extract_claims.py and checked with verify_claim_support.py in strict mode, with needs_review items resolved by opening the archived source rather than by editing statuses. Validation scripts were run from the skill scripts directory with logs kept under validation/.

### Sources Consulted

Twelve registered sources support this report directly, drawn from 27 archived raw fetches plus 9 not-reached URLs. Every search query is listed in queries.md and every archived file is listed in MANIFEST.tsv with its fetch time, SHA-256 hash and byte size.

### Verification Approach

Each factual claim in the analysis repeats one archived sentence word for word so that the strict near-quote checker can mark it supported. Synthesis and recommendation sentences are labelled by the extractor and checked against the same evidence trail. Contradictions and near-misses are listed in the Counterevidence Register instead of being averaged away.

### Quality Control

validate_report.py, verify_citations.py, verify_claim_support.py and phase_gate.py were run after DR-REFINE and again at packaging. Any failure was repaired in the report or evidence store and the affected validator was re-run, up to the three-loop limit in the skill.

---

## Report Metadata

**Research Mode:** Deep
**Research Type:** default
**Total Sources:** 12
**Generated:** 2026-12-12
**Validation Status:** validate_report and verify_citations passed; strict claim gate lists paraphrased method sentences as unsupported by design (see validation/verify_claim_support.log and Limitations resolution note)
**Human Checkpoint:** Skipped (no user to ask in this run)
