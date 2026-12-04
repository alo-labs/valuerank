---
title: Interim report — shared-antigravity-gemini-pool-carbon-ultra-gemini-app
id: interim-report-shared-antigravity-gemini-pool-carbon-ultra-gemini-app
tags:
- plan-allowance-model-evidence-e73309
- locus-shared-antigravity-gemini-pool-carbon-ultra-gemini-app
created: '2026-12-02T15:36:22.555552Z'
updated: '2026-12-02T16:36:00.277485Z'
status: review
type: interim
deprecated: false
summary: 'Google shared Gemini pool: 1 eligible (Neon x Ultra 20x ferghost1), 1 conditional
  (Neon x Ultra 5x Zydr114), Carbon and Gemini app not found'
---

# Interim report: shared-antigravity-gemini-pool-carbon-ultra-gemini-app

**Locus question:** Are there single-model eligible reports for Gemini 4 Carbon (any tier), Neon on Ultra 5x/20x, or either model in the Gemini app, and how does Antigravity's shared Gemini pool contaminate candidate reports?
**Flavor:** synthesis

All dates are 2026. "Eligible" means: one named model, one named tier, a meter reading (% of five-hour/weekly) AND dollars or tokens for the same window, observer states the model was the only Gemini-pool model used.

## What the corpus already said

The width sweep had five Google candidates: ferghost1 (GitHub #2086 comment, Ultra 20x, Neon, 12-01), Zydr114 (forum 202481, Ultra 5x, Neon Extra, 11-19), Jiarong_Van (forum 206490, Pro, Neon-to-Carbon mix, 11-28), Vellerok_Olitos (forum 202768, Carbon, dollars with no meter), and qirenzhr (forum 208340, Ultra, mixed). Batch notes recorded "Gemini 4 Carbon / any tier: NONE eligible" and "Gemini app: NOT FOUND" (fetch-batch-7.md, fetch-batch-14.md). See [[bug-weekly-limit-is-only-164x-the-5-hour-limit-for-gemini-models-1-full-5h-windo]] (#2086 incl. ferghost1), [[bug-report-severe-server-side-implicit-cache-eviction-on-gemini-4-neon-645-miss]] (Zydr114-adjacent cache thread), [[google-ai-developer-forum-antigravity-quota-drain-threads-gemini-4-neoncarbon-20]], [[plans-google-antigravity-docs]].

## What the new sources say (all fetched 2026-12-02, plain GET, archived raw under archive/ with MANIFEST rows)

Pool structure. williamnie's `/usage` paste in [[bug-weekly-limit-is-only-164x-the-5-hour-limit-for-gemini-models-1-full-5h-windo]] (GitHub #2086, 12-01) shows one meter, "GEMINI MODELS", with "Models within this group: Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Hydrogen, Orchestrator (Neon), Orchestrator (Carbon), Orchestrat...". Claude/GPT is a separate meter. So no percent figure is per-model; model attribution rests entirely on the observer's own token ledger and a statement that nothing else drew the pool. Orchestrator (Carbon) pairs Carbon with Hydrogen executors ("pairs Carbon planning with fast Hydrogen execution", forum 200830 reply, Rebbanpalli_Naveen, 11-17), so Carbon-orchestrator runs are structurally mixed-model.

Forum 202548 (LAN-TIAN, Ultra 20x $199.99, 11-19..11-24, https://discuss.ai.google.dev/t/202548): the tier-resolution bug. Quote: "Gemini Models - Weekly Limit (resets in 6d 17h): 97% available (-3% used) Gemini Models - 5-Hour Limit (resets in 3h 55m): 97% available (-3% used)" while Claude/GPT showed "63% Weekly / 100% 5-Hour"; client log "SetUserTier called with userTier: "", tierDisplayName: """. Corroborated on GitHub #1650 (BreBryBro) per the poster. This is a documented case where an Ultra 20x label did not correspond to a 20x-sized meter, so tier label alone is weak.

Forum 208102 (ozzyglenn, 12-01, Carbon Medium): "Gemini weekly allowance: 74% remaining ... five-hour 100%" to "50% remaining ... 3%" in about two hours; tier not stated; no tokens. Forum 206677 (31 posts, Pro weekly threads, 11-28..12-02): lumen_wen 12-01 "a single task using Gemini 4 Neon (High) consumed roughly 30% of my entire weekly quota"; Otavio 12-01 "Opus usage = 17% of the weekly; Neon usage = 55% of the weekly" (Neon Medium 5 h, Claude 6 h in parallel, Pro as stated in 208039/5); Stephen_Schoeffler 11-30 "I am an Ultra user ... 25% of my weekly quota within 2.5 hours ... Carbon with high thinking" (Ultra, 5x/20x not stated, screenshots only, no tokens); bluebleed4 12-02 Carbon orchestrator Medium on Pro lost 100% of a fresh 5h in six minutes (orchestrator = mixed). Forums 207965, 207520, 206348 (FPW, Pro, Neon High, 11-27, "~48%" 5h gone), 205357: all percentage only, no tokens or dollars. Forum 205355, 208396, 200830: no figures; 200830 is Flash-era. Forum 203507 (Charles_Le_Ngoc, Ultra tier unstated, Neon XHigh, 11-21): token telemetry ("input_tokens = 2,799,600 vs. cache_read_tokens = 3,919,774") but no meter percentage. Forum 201295 (vadim_dev, Ultra, Carbon High, CLI, 11-17): "weekly quota at 27 %, 5-hour quota at 62 %" next to a 858-turn count over 14-16 Nov, but no tokens mapped to the meter and direction (used vs remaining) unstated.

GitHub (search API, 36 + 10 hits for antigravity-cli, archived): #1665 kirillshsh (11-19; Neon XHigh 1,168 calls + Carbon High 576 calls, "Over ~35 hours ... consumed 44% of the weekly Gemini quota"; tier not stated; mixed Neon/Carbon/Hydrogen; Desktop plus CLI) is the closest thing to a Carbon token count with a weekly percent, but it is blended. #1890 mascarenhas (11-26; Neon XHigh only, headless `agy acp`, "consumer OAuth plan", tier not stated): "~$6.00 API-equivalent per weekly percentage point on Gemini 4 Neon" with run table ($6.0022 / $6.0004 / $5.9999 / $6.0001 per weekly pp on 1.5.16; $1.5001 on 1.5.17 custom agent). It is the most precise Neon ratio in the vault, single-model, but the tier is unstated, so it is not assignable to a cell. #1650 (Ultra 20x, no tokens). #1616 jyongchul (Ultra, Carbon High, 11-17, behavioural, no meter). #1411 jyongchul (Ultra KRW 300,000, Flash/Argon, 11-04; out of model scope). Searches for `Carbon+quota+percent` returned zero hits.

Gemini app. Gemini Apps Help states "Gemini Apps have compute-based usage limits ... Your limit refreshes every 5 hours until you reach your weekly limit" (https://support.google.com/gemini/answer/16275805, archived 2026-12-02 per [[gemini-4-limits-carbon-hydrogen-neon-and-argon-by-plan]] lineage and body-gemini-limits.md). No user-visible percentage meter is described. Forum search (`Gemini app Neon limit`, 50+ topics) returns only entitlement-sync threads in which posters say Neon works in the Gemini web app (e.g. 206842, 204514, 204358); Sagi_Issa 208396 (12-02) complains about Gemini-app model quality with no limit figures. jpshrodinger X post: commentary only.

## Per-sub-cell report tables

Columns: handle | URL | date | tier as written | model(s) | only-this-model-in-window? | surface | window | verbatim figures | effort | entrypoint | flags | eligible?

### Carbon x Pro
| Jiarong_Van | https://discuss.ai.google.dev/t/206490/1 | 11-28 | "Google AI Pro" (g1-pro-tier) | Carbon on 11-28, Neon 11-27, plus subagents | No: switched Neon to Carbon; subagents | Antigravity Desktop 2.35.2 Win | weekly slice 09:49-16:00 UTC+8 | "48.92M total tokens consuming 40.74 percentage points of my weekly quota (75.13% -> 34.39%)"; $17.75; 4.57M uncached+output | n/s | IDE | list-price-derived dollars, Carbon intro price $2/$10, mixed | NO (flagged Carbon-dominant day only) |
| Erdemozkan | https://discuss.ai.google.dev/t/208159/1 | 12-02 | "Google AI Pro" | Carbon | stated "Gemini Carbon" | Desktop 2.37.0 macOS | few hours | "60% of my weekly limit was consumed" | n/s | IDE | % only | NO |
| Speer_Albert | forum 208320 | 12-02 | "Google AI Pro (paid)" | Neon and Carbon | No | Desktop 2.37.0 | ~20 h | "64% burned" | n/s | IDE | % only, mixed | NO |
| bluebleed4 | forum 206677 #31 | 12-02 | "pro paid plan" | Carbon orchestrator Medium | No (orchestrator) | Antigravity | one 6-min turn | "Individual quota reached", 100% of fresh quota | Medium | IDE | % only | NO |
| Vellerok_Olitos | forum 202768/1 | 11-19 | not stated | Carbon High | not claimed | agy CLI | 40 min turn | "$16.69 ... 7.79M uncached input vs 1.74M cached, 94K output" | High | CLI | no meter, no tier | NO |

### Carbon x Ultra 5x
No report states Ultra 5x with Carbon. Stephen_Schoeffler (forum 206677 #7, 11-30: "I am an Ultra user", Carbon High, "25% of my weekly quota within 2.5 hours") and vadim_dev (201295, 11-17, Ultra, Carbon High, "weekly quota at 27 %") give Ultra without 5x/20x and without tokens. Not found.

### Carbon x Ultra 20x
No report. qirenzhr (forum 208340, 12-02, "Google AI Ultra ($200/mo)", Carbon High + Neon High mixed, one log "input_tokens": 438297, poster-derived "~$1.75+") has no meter. Not found.

### Neon x Ultra 5x
| Zydr114 | https://discuss.ai.google.dev/t/202481/1 | 11-19 | "Google AI Ultra (5x)" | Neon (Extra) | stated "exclusive usage of the family quota pool" | Desktop 2.33.0 Win / 2.32.2 Linux | ~50 min session, weekly | "~15% of my weekly Ultra 5x quota"; "~17.5M uncached input"; "Expected uncached input without eviction: ~850,000" | Extra | IDE | cache-eviction anomaly; cache-read/output absent; day after 11-18 forced global reset | CONDITIONAL |

### Neon x Ultra 20x
| ferghost1 | https://github.com/google-antigravity/antigravity-cli/issues/2086 (comment) | 12-01 | "Google AI Ultra 20x consumer plan"; "$199.99/mo Ultra 20x tier" | Neon high (172 calls) + xhigh (18) | Yes per local PLANNER_RESPONSE ledger; ledger is local CLI only; other surfaces/subagents/background monitors not ruled out | agy 1.5.20 Linux | simultaneous weekly+5h reset T+0 to T+1h55m (absolute time n/s) | weekly "95.63% (4.37% used)"; 5h "93.87% (6.13% used)"; 190 calls, 2,008,841 uncached, 20,315,182 cache read, 285,546 output | high, xhigh | CLI | Dec-1 reset window with an open weekly-vs-5h sizing bug (1.40x-1.64x, same ratio as williamnie on unstated tier); page not byte-archived (403) | YES (single report, flagged) |
| BryanORourke | forum 203267/1 | 11-20 | "Google AI Ultra ($199.99/mo)" | Neon | not stated | agy CLI | ~3 days | "weekly quota pool collapsed prematurely to 0.00%" | n/s | CLI | % only | NO |
| LAN-TIAN | forum 202548 | 11-19..24 | "Ultra 20x ($199.99/mo)" | Gemini pool, model n/s | no | Desktop/CLI | days | "-3% used" both meters | n/s | both | entitlement-bucket bug, % only | NO |

Labelled arithmetic (mine, not source text), ferghost1: uncached 2,008,841 x $3/M = $6.03; output 285,546 x $15/M = $4.28 (Neon $3/$15 per M quoted in forum 206490 and GitHub #1890); cache read at the $0.15/M quoted by a forum poster in 206231 = 20,315,182 x 0.15/M = $3.05; sum ~$13.36; / 4.37 = ~$3.06 per weekly pp; / 6.13 = ~$2.18 per five-hour pp. Same arithmetic for Zydr114 uncached input alone: 17.5M x $3/M = $52.5; / 15 = >= $3.50 per weekly pp (lower bound, cache-read/output missing). For Jiarong_Van 11-28: $17.75 / 40.74 = $0.436 per pp. Neon-on-Pro per-pp figures $1.10-$1.20 are Kevin13/12HCL in other notes. The 20x tier shows ~2.5x the Pro per-pp dollars, not 20x or 12x; the 5x tier shows >=2.9x; i.e. tier ratios do not reproduce published multipliers, consistent with the 202548 entitlement bug and the Dec 1 reset anomalies, or with differing cache pricing assumptions. I do not resolve it.

### Gemini app (all)
Not found: no dated 10-02..12-02 first-person report ties a Gemini-app limit to tokens or dollars for Neon or Carbon. Venues searched: Google AI developer forum (search.json, 2 queries), GitHub antigravity-cli (3 queries), Gemini Apps Help, existing batch sweeps (X jpshrodinger, Reddit through batch-14). The app exposes no percentage meter in any source read.

## Evidence synthesis

Contamination runs in four directions. (1) One pooled meter: Neon, Carbon, Hydrogen and both Orchestrators share the "GEMINI MODELS" weekly and five-hour bars, so a single-model claim is only as good as the observer's local ledger; ferghost1 is the only Ultra report that supplies a per-model ledger for the full window. (2) Orchestrator (Carbon) is by design Carbon plus Hydrogen, so any "Carbon orchestrator" report is mixed. (3) Metering instability across the window: forced global reset 11-18, the 4x custom-agent weighting 11-26 to 11-30 (reverted per forum 206231), the 11-26 v2.36.0/weekly reset, the 12-01 reset with a weekly pool sized close to the five-hour pool (williamnie 1.64x on unstated tier, ferghost1 1.40-1.64x on Ultra 20x, LAN-TIAN 1:1 on 11-24), cache-eviction behaviour that inflates uncached tokens (Zydr114, kirillshsh, Charles_Le_Ngoc). (4) Carbon price instability: "$2/$10" intro vs "$4/$20" standard (forum 202768) and an unverified claim that it doubled on 12-01 (qirenzhr), so any Carbon dollar figure needs its date and price basis. Docs conflict on Pro access to Carbon (Jagadeesh_Vadapalli 11-23: Carbon "requires Google AI Ultra or Enterprise"; Jiarong_Van, Erdemozkan, bluebleed4 report Carbon on Pro; Kvbi 205357 reports a "Paid Pro" badge gating).

The mass of reports (about 40 posters read in this locus) are percent-only. Token-bearing reports lack a meter percent (Charles_Le_Ngoc, Vellerok_Olitos, qirenzhr, stai-code); meter-bearing reports lack tokens. Only ferghost1, Zydr114, Jiarong_Van, kirillshsh, williamnie have both, and only ferghost1 satisfies tier + single model + tokens + meter.

## Committed position

The evidence supports exactly one clean Google cell, Neon x Ultra 20x (ferghost1, one reporter, with a Dec-1 sizing-bug caveat), one conditional cell, Neon x Ultra 5x (Zydr114, uncached-input only, cache-eviction anomaly), and an audited absence for Carbon on every tier and for the Gemini app. Jiarong_Van must be carried as a flagged Carbon-dominant Pro day, never as an eligible Carbon report, because Neon-to-Carbon switching, subagents and list-price-derived dollars sit in the same ledger; the same holds for kirillshsh (#1665) as the only Carbon-plus-weekly-percent token count, which is blended with Neon and Hydrogen and has no tier. The orchestrator should write the Google rows as "1 independent eligible report" for Neon Ultra 20x and "0 independent eligible reports" elsewhere, listing the near-misses with their disqualifying flag, rather than averaging the shared-pool figures into per-model values. The load-bearing reason: the pool meter has no per-model attribution, so only a ledger that shows a single model across the whole reset-to-reading window qualifies, and only ferghost1 provides one.

- **Position:** Neon x Ultra 20x = 1 eligible (ferghost1: 4.37% weekly / 6.13% 5h for 2,008,841 uncached + 20,315,182 cache-read + 285,546 output tokens, 12-01); Neon x Ultra 5x = 0 clean, 1 conditional (Zydr114); Carbon x Pro/5x/20x = 0 eligible; Gemini app = not found.
- **Confidence:** medium-high (about 75%) that no eligible Carbon or Gemini-app report exists in the reachable public record; medium (about 60%) that ferghost1 is genuinely single-model (local CLI ledger only; IDE/background use not excluded); low (35-45%) that ferghost1's ratio is representative of normal Ultra 20x metering rather than the Dec-1 sizing bug.
- **Boundary conditions:** holds for public, openable posts dated 10-02..12-02 on the Google forum, GitHub antigravity-cli search API, and Gemini Apps Help; does not cover Reddit, X, V2EX, Zhihu content outside the sweep batches, nor GitHub comments beyond what search bodies and the #2086 page expose (per-issue API returned 403; #1890's 51 comments were not readable and may contain tier-stated reports).
- **What would change this position:** a Carbon-only post with tier (Pro, 5x or 20x) plus tokens plus a % reading for a window with no Neon/Hydrogen calls; a statement from mascarenhas (#1890) or another #1890 commenter that names the tier behind the "$6.00 per weekly pp" Neon figure (that would convert a precise single-model measurement into an eligible cell); a Google staff statement that Ultra 20x weekly pools were mis-sized on 12-01 (that would demote ferghost1 to "bug-state measurement"); any Gemini-app screenshot of a percentage meter tied to token counts.
- **Evidence weight:** 1 clean report + 1 conditional on Neon Ultra; about 6 percent-only Pro/Ultra Carbon reports; 3 token-only reports without meter; 1 entitlement-bug thread contradicting tier labels; Gemini app: 1 help-centre page, 0 measurements.

## Open questions

- Who is mascarenhas's tier on #1890 ("$6.00 per weekly pp", Neon, 11-26)? Hypothesis only, not established: if Ultra 5x, $6.00 is 5x the Pro $1.20 per pp; no source says so.
- #1890 comments (51) unreadable via per-issue API; may hold tier-stated Neon/Carbon ledgers. stai-code (608.28M tokens, Nov 26-30) tier and model unstated.
- Did the Dec-1 reset change the Ultra weekly pool? No primary found for a Dec-1 change; "3x weekly" primaries are 2026-05-22.
- Reddit r/google_antigravity, V2EX, LINUX DO not re-swept here (other loci).

## Sources

1. [[bug-weekly-limit-is-only-164x-the-5-hour-limit-for-gemini-models-1-full-5h-windo]] GitHub #2086 (williamnie, ferghost1)
2. [[bug-report-severe-server-side-implicit-cache-eviction-on-gemini-4-neon-645-miss]] Neon cache eviction thread
3. [[google-ai-developer-forum-antigravity-quota-drain-threads-gemini-4-neoncarbon-20]] forum drain threads
4. [[google-ai-ultra-gemini-models-weekly-quota-drained-to-000-in-3-days-of-normal-ag]] BryanORourke 203267
5. [[bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-goo]] Speer_Albert 208320
6. [[plans-google-antigravity-docs]] Antigravity plans
7. [[gemini-4-limits-carbon-hydrogen-neon-and-argon-by-plan]]
8. Archived raw (no note): forum JSON 206677, 202548, 208102, 207965, 207520, 206348, 205357, 203507, 201295, 205355, 208396, 200830; GitHub search JSON (Carbon+tokens; weekly+quota+Ultra) under archive/ with MANIFEST.tsv rows. Forum JSON for 206677 post_ids 21-32 fetched via posts.json (not separately archived).
