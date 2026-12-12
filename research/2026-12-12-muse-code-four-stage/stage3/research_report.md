# Research Report: A second independent observer for Muse Code Ember allowances (Stage 3)

## Executive Summary

| Item | Statement |
|---|---|
| Verdict | No qualifying second independent observer (anyone other than NavHur/slopsubs, not repeating it) was found who reports a measured Muse Code gauge percentage moved by a known token count or list-price cost for Ember 1.1 or 1.0, dated 2026-10-02 or later; bounded null within the channels searched (analysis, see Synthesis) |
| Closest independent observation | jeong-sik/masc pull request 54694, muse 1.4.25, Ember 1.0, 2026-11-25: the gauge read the same before and after, so it does not meet the moved-gauge test (Finding 1; analysis in Synthesis). |
| Absolute allowance | The only absolute High-tier figures are web-portal weighted units, with no model named (Finding 3); Muse Code weekly size: reported unpublished by the tracker (quoted below) |
| Confidence | Medium; the null holds within the channels searched, and channels that timed out or were challenged are recorded as not reached |
| Validation | See the README and validation/ logs for the gate results of this repair run. |

#### Closest independent Ember observation, quoted from its source (masc PR 54694)

`muse usage --json` read window 3 %, weekly 1 % before and after. [1]

#### Muse Code weekly size, quoted from the tracker page

Not published: the size of Muse Code's weekly limit, and the exact reset times. [9]

---

## Introduction

### Research Question

| Item | Text |
|---|---|
| Question | What measured usage allowance does Ember 1.1 (failing that, Ember 1.0) get on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200)? |
| Operational goal | A second independent observer, anyone other than NavHur/slopsubs and not someone repeating it, who reports a measured Muse Code plan reading for Ember 1.1 or 1.0 as a weekly or five-hour gauge percentage moved by a known token count or a known list-price cost, dated 2026-10-02 or later. absolute allowance numbers in any unit (for example web-portal weighted units) are also wanted with tier and date |
| Rules | Brief rules: five-hour readings never converted; weekly to monthly x52/12; tier-multiple-scaled figures never count; flag readings before the metering fix (2026-10-12 22:31 UTC) and in the free week (2026-12-08 to 2026-12-15) |

### Scope and Methodology

| Item | Where it is recorded |
|---|---|
| Scope, retrieval channels, archive conventions | Appendix: Methodology; research-plan.md; scope.md |
| Every query and archived file | queries.md; MANIFEST.tsv; archive/ |
| Assumptions and decision rules | run_manifest.json (assumptions); Appendix: Decision Rules |

---

## Main Analysis

### Finding 1: The masc Ember 1.0 session (2026-11-25)

#### Session header, quoted (jeong-sik/masc PR 54694)

muse 1.4.25 on macOS, 2026-11-25, provider `meta`, model `muse-ember-1.0` [1]

#### Token table, quoted

The four requests add up to input 93851, cache read 69980, output 264, reasoning 91; the two reviews to input 28052, output 449, reasoning 194. [1]

#### Gauge readings, quoted

`muse usage --json` read window 3 %, weekly 1 % before and after. [1]

### Finding 2: The Polaris and Usage-Monitor pull requests

#### Polaris pull request 148, quoted

A dev Desktop App on a Daemon built from this branch, with a throwaway POLARIS_HOME, ran one real Muse Turn (muse-ember-1.1). [4]

Plan Limits show Muse Code as "Everyday · as of 4m ago" with both windows, from Muse Code. [4]

#### Usage-Monitor pull request 2136, quoted (inside the free-week flag window)

At 2026-12-08T07:35:35Z the live quota-windows payload carried the muse-code 5h window at 100% (resets 2026-12-08T12:09:23Z) and the weekly window at 64% (resets 2026-12-14T00:00:00Z) [5]

### Finding 3: The developing-today High reading (2026-10-27)

#### Issue 1167 comment, quoted

Weekly limit: 8% used (API exact 8.83%), resets Nov 1, 2026 6:00 PM CT [2]

#### Exporter issue 1301 comment, quoted

Window 1023570000/100000000000, weekly 26484231500/300000000000, same reset epochs, free credits 14857 minor units. [3]

### Finding 4: Gap channels (coverage table)

| Channel | Outcome in this run | Log |
|---|---|---|
| Arctic Shift, r/MuseAgent, r/LocalLLaMA, r/opencode (run 1, comments and posts after 2026-10-13) | usable pages; no qualifying reading [10] | queries.md; archive/as-*.json |
| Arctic Shift, r/MetaAI posts (repair 2 grid, 1-week windows) | title 13 OK of 28 calls, selftext 1 OK of 6; 422 timeouts on the rest; no qualifying reading | repair2/arctic_shift_grid.tsv |
| Arctic Shift, r/singularity posts (repair 2 grid) | title 13 OK of 27, selftext 16 OK of 23; stopped at the 40-minute cap; no qualifying reading | repair2/arctic_shift_grid.tsv |
| Arctic Shift, r/MuseAgent, r/LocalLLaMA, r/opencode posts (repair 2 grid) | not reached by the grid (cap used on r/singularity timeouts) | repair2/RESUME.md |
| Arctic Shift, comments pass (all five subreddits) | not run in repair 2 (posts only) | repair2/RESUME.md |
| Wren-Assistant follow-up (parent thread, siblings, author history) | no percentage, token count or dollar figure | repair2/step2_wren_followup.md |
| Archive screen for Ember or Muse Code with a percentage | 191 unique items; 76 match the terms; 4 also carry a percentage, none a Muse Code gauge (a benchmark list, a role-play post and two unrelated posts) | repair2/grid_screen_result.md |
| GitHub Discussions (muse-code-sdk; developing-today/code) | no discussions; pre-2024 threads only | queries.md |
| YouTube search pages | consumer Muse plan and OpenRouter videos; no plan-gauge measurement | queries.md; archive/youtube-*.html |
| Mastodon tag timeline (musecode) | no Ember gauge reading [11] | archive/mastodon-musecode-tag.json |
| Hacker News Algolia (Muse Code Ember comments) | 27 comments; no gauge reading [12] | archive/hn-algolia-muse-code-ember.json |
| Qiita, Zenn, note.com, Juejin, CSDN | no Muse Code plan gauge; CSDN shell page with zero hits | archive/*-muse-code-*.json, *.html |
| Zhihu; V2EX; DuckDuckGo | Zhihu 403; V2EX API 404; DuckDuckGo 202 challenge, not bypassed | not-reached.tsv |

### Finding 5: Official flags and prices

#### Free-week flag, quoted (Meta pricing page)

Muse Ember 1.1 ( muse-ember-1.1 ) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026. [6]

#### Everyday and High plan cards, quoted (Meta Muse Code page)

Send 10-50 prompts every 5 hours, including image and video uploads [7]

5x more usage than the Everyday Usage plan [7]

#### Metering-fix post, quoted (fxTwitter mirror of the Alexandr Wang post)

we have identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full. [8]

"created_at":"Mon Oct 12 22:31:38 +0000 2026" [8]

#### Weekly size on the tracker page, quoted

Not published: the size of Muse Code's weekly limit, and the exact reset times. [9]

#### Muse app plans on the tracker page (a different product from Muse Code; not a reading)

Paid plans raise a weekly allowance: Power ($20/mo) gives 500M Muse tokens per week and Maximum ($100/mo) gives 3B Muse tokens per week [9]

---

## Synthesis

This section is the author's analysis. It carries no citation markers and quotes no source; the figures it uses are the quoted spans of the findings above, and the arithmetic is the author's.

Taken together, the findings support one conclusion across every tier: no qualifying second independent Ember observer was found, and the Ember allowance per tier still rests on the single Stage 1 observer.

The masc session is the nearest independent Ember 1.0 evidence because it pairs exact token counts with before-and-after gauge values, but zero movement on an unstated tier cannot yield a denominator for any tier.

The gauge reports whole percents, so zero movement shows only that the delta was below the rounding threshold. At Ember 1.0 list prices the masc tokens come to about $0.006 including the reviews and about $0.003 for the requests alone, derived here and not stated by the source.

The Polaris pull request shows an Everyday Ember 1.1 turn metered through Muse Code without a before-and-after pair or a token count, so it is tooling evidence and not an allowance measurement.

The Usage-Monitor payload falls inside the free-week flag window and names no model, so it cannot become an Ember reading under any conversion rule.

The developing-today figures imply a High five-hour weighted limit of 100e9 and a weekly weighted limit of 300e9 on 2026-10-27. That answers the absolute-numbers part of the brief for High in weighted units only. No model is named, no token count is paired with the 8.83% weekly value, and the account is a pooled coding-agent account, so the reading says nothing about Ember weighting.

The tracker's token figures belong to the Muse app plans, which are a different product, and Muse Code's own weekly size is reported as not published.

Figures for High, Power and Maximum obtained by multiplying the Everyday slopsubs reading by 5x, 20x and 80x remain scaled labels and must never be presented as second-observer evidence.

## Limitations

This section is the author's own account of the limits of the run, recorded in the logs named in Finding 4; it carries no citation markers.

Several channels are recorded as not reached rather than searched to completion: the Arctic Shift grid ended at its 40-minute cap with r/MuseAgent, r/LocalLLaMA and r/opencode posts and all comments unrun in repair 2, and many of its calls returned HTTP 422 timeouts on r/MetaAI and r/singularity.

Zhihu returned 403, the V2EX search returned 404, and DuckDuckGo returned a 202 challenge that was not bypassed.

X and Threads were not searched behind a login because the brief forbids logging in, and YouTube was assessed from search-result pages rather than from individual video descriptions.

Windows that returned exactly 25 items were not paginated, so a reading beyond the first 25 items of a window could have been missed.

The masc zero-movement bound depends on whole-percent gauge rounding, on whether automated-review tokens meter identically to request tokens, and on an unstated subscription tier.

The developing-today weighted-unit limits come from a single pooled account on a single date, and conflicting fixture values in other repositories were not re-litigated.

This report does not re-report Stage 1 slopsubs readings A1 and A2 as new findings; they remain the baseline one-observer measurements against which the missing second observer is defined.

## Recommendations

Any future second-observer reading should record the Muse Code client version, the subscription tier, the contributor-mode setting, the effort setting, and before-and-after `muse usage --json` values around a load whose tokens are summed from the session journal.

The load should be large enough to move the weekly gauge by several whole points so that rounding cannot swallow the signal, and it should be repeated on a second account or a second week.

Readings should avoid the 2026-12-08 to 2026-12-15 free-week window or else state explicitly how subscription metering was distinguished from free API use.

The Ember allowance question should be treated as still single-observer until a fresh controlled reading pairs `muse exec --json` token logs with before-and-after gauge values.

## Counterevidence Register

| Claim tested | Counterevidence | Disposition |
|---|---|---|
| Masc qualifies as second observer | Gauge delta is zero points in both windows and tier is unstated [1] | Rejected as qualifying; retained as a bound |
| Polaris qualifies as second observer | Ember 1.1 turn verified with no before-after pair or tokens [4] | Rejected; tooling evidence only |
| Developing-today qualifies as second observer | No model named and no tokens paired to 8.83% [2][3] | Rejected for Ember; accepted for High weighted units |
| Official absolute Muse Code weekly limit exists | The tracker reports the weekly size as not published; the Meta plan cards give prompt counts and multiples, not a weekly size [7][9] | Rejected |

## Claims-Evidence Table

| Claim | Evidence | Status |
|---|---|---|
| Masc gauge read window 3 %, weekly 1 % before and after [1] | Verbatim masc pull request sentence | Exact quote |
| Polaris ran one real Muse Turn (muse-ember-1.1) [4] | Verbatim Polaris pull request sentence | Exact quote |
| Developing-today weekly 8.83% on High [2][3] | Verbatim issue and exporter sentences | Exact quote |
| Muse Code weekly size not published [9] | Verbatim tracker sentence | Exact quote |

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

| Item | Record |
|---|---|
| Process | deep pipeline of phases.yaml through critique and packaging; curl and gh CLI; raw bytes archived with arch.sh |
| Repair run 2 | Arctic Shift grid, Wren-Assistant follow-up, validation repair; see README.md and repair2/PROGRESS.md |
| Decision rules | as in the Introduction; recorded in run_manifest.json (assumptions) |
| Sources and logs | sources.jsonl; queries.md; MANIFEST.tsv; not-reached.tsv |
| Claim ledger | claims.jsonl rebuilt from this report; how it was rebuilt is in README.md and validation/ |
| Validation | logs in validation/ |

---

## Report Metadata

| Field | Value |
|---|---|
| Research Mode | Deep |
| Research Type | default |
| Total Sources | 12 |
| Generated | 2026-12-12 |
| Validation Status | See validation/ logs and README |
| Human Checkpoint | Skipped (no user to ask in this run) |
