# Muse Code Ember allowance: is there a second independent observer? (Stage 4, HyperResearch full)

Verdict: no qualifying second independent observer was found in Stage 4. The only usable Ember readings remain NavHur/slopsubs alone (Stage 1 A1/A2); the closest independent Ember observation (jeong-sik/masc, Stage 3) is a zero-movement bound, and Stage 4's new gauge artefacts (Orca, agent-dashboard, paseo) carry no Ember model or token pairing. This is a bounded null over the channels listed in section 3, not proof that no such post exists anywhere.

## 1. Question and Qualifying Test

What measured usage allowance does Ember 1.1 (failing that, Ember 1.0) get on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200)? A qualifying second observer must be anyone other than NavHur/slopsubs and not someone repeating it, reporting on a separate account with a separate measurement: a weekly or five-hour gauge percentage moved by a known token count or a known list-price cost for Ember 1.1 or 1.0, dated 2026-10-02 or later. Absolute allowance figures in any unit with tier and date are also wanted. Five-hour readings never convert to weekly or monthly; weekly to monthly is times 52 divided by 12. Figures scaled by tier multiples (High 5x, Power 20x, Maximum 80x) are labelled scaled and never count as an observer. Ember list prices per 1M tokens (input/cached/output) are Ember 1.0 $0.10/$0.004/$0.50 (above 200K input $0.30/$0.012/$1.50) and Ember 1.1 $0.07/$0.002/$0.35 [1][2]. Readings before Meta's metering fix (2026-10-12 22:31 UTC) and readings in Meta's free Ember 1.1 API week (2026-12-08 to 12-15) are flagged, not discarded silently [3].

## 2. Baseline: Stage 1-3 Readings (Not New)

Stage 1 A1: slopsubs, Ember 1.1, Everyday, weekly, 35% to 63% for $1.79 list on 2026-12-08, giving $6.40 a week ($27.74 a month, 5.55x the $5 price); flagged inside the free-API week window, contributor mode not restated for this reading. Stage 1 A2: slopsubs, Ember 1.0, Everyday, five-hour, about $1.35 per window; never converted. Stage 3: jeong-sik/masc PR 54694, Ember 1.0, tier unstated, five-hour 3% to 3% and weekly 1% to 1% (delta zero) for roughly $0.006 list combined — a zero-movement bound, not a moved gauge [4]. Stage 3: developing-today/code issues 1167/1301, High, model unnamed, 100e9 weighted units per five hours and 300e9 per week [5]. Stage 3 also re-verified luxdotdev/polaris PR 148 (Ember 1.1 Everyday, no before/after pair) and Usage-Monitor PR 2136 (weekly 64%, no model, free-week flag) [4][5]. None of these is re-reported as new Stage 4 evidence.

## 3. Stage 4 Search: Channels and Volume

Stage 4 ran the HyperResearch full pipeline by hand (sequential fetcher/analyst/critic/drafter/synthesizer roles; no subagent tool, browser lane skipped per instruction, no logins, no bot-challenge bypass). Channels newly swept: GitHub issues/code/commits/PRs for muse usage payloads across integrations (Plaintext-Lab/headroom, EliePoltorak/agent-dashboard, stablyai/orca, getpaseo/paseo, nightly-labs/openbot, vertopolkaLF/codex-minibar, luxdotdev/polaris already in baseline); Bluesky public search API (403, not reached); Mastodon musecode tag timeline (24 statuses, newest 2026-12-11, none a gauge reading); Lobsters search (no Ember hit returned); YouTube search pages for Muse Code Ember weekly limit and usage weekly (titles are consumer/OpenRouter/free-route videos, no plan-gauge video with Ember tokens); Threads search page (no Ember gauge text extracted); fxTwitter mirror for the known Wang metering-fix post [3]; Japanese Qiita API and note search, Chinese Juejin search, Korean Velog search (no gauge reading); usage trackers aiusagelimits meta page, aiplans.dev home, wokey.ai home (no Ember gauge) [1]. Arctic Shift was not queried for r/MetaAI, r/singularity, r/MuseAgent, r/LocalLLaMA or r/opencode per coordination note; one other-subreddit probe (r/ClaudeAI) returned HTTP 422 timeout and was logged. Volume: 20 archived raw fetches in stage4/MANIFEST.tsv (plus queries in stage4/queries.md and unreachable URLs in stage4/not-reached.tsv); see the stage README for the full count.

## 4. Every Ember Reading Found or Re-verified

| Date | Observer | Tier | Model | Gauge and window | Tokens or cost | Flags | Archive file |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs A1 (Stage 1 baseline) | Everyday $5 | Ember 1.1 | weekly 35% to 63% | $1.79 list (150.8M cached, 7.9M input, 2.68M output) | free-week window; single observer | stage1/archive/slopsubs-commit-b41e13f9.json |
| 2026-11-16 | NavHur/slopsubs A2 (Stage 1 baseline) | Everyday $5 | Ember 1.0 | five-hour 3% | about $0.0405 total, about $1.35/window | single observer; cache unknown | stage1/archive/slopsubs-pr84.api.json |
| 2026-11-25 | jeong-sik/masc PR 54694 (Stage 3) | unstated | Ember 1.0 | five-hour 3% to 3%; weekly 1% to 1% | about $0.006 list combined | zero-movement bound; post-fix | stage3/archive/gh-masc-pr54694-api.json |
| 2026-11-06 | stablyai/orca PR 38907 (Stage 4 new) | Everyday | not named | five-hour 9%; weekly 3% (muse usage --json) | no work or tokens paired | gauge without model; disqualified | archive/gh-orca-pr38907.json |
| 2026-12-09 (checked) | EliePoltorak/agent-dashboard #73 (Stage 4 new) | unstated | not named | five-hour 12%; weekly 34% example | none paired | parser example; disqualified | archive/gh-agentdash-73.json |
| unstated | getpaseo/paseo #6161 (Stage 4 new) | unstated | not named | five-hour 100% left; weekly 99% left | none paired | disqualified | archive/gh-paseo-6161.json |
| 2026-10-27 | developing-today/code #1301 (Stage 3) | High $15 | not named | 100e9 units/5h; 300e9/week | weighted units only | absolute units, not Ember | stage3/archive/gh-devtoday-1301-comments.json |

No new row satisfies moved gauge plus named Ember plus known tokens/cost plus tier plus date at once. Orca PR 38907 is the strongest new artefact — a real Muse Code 1.4.14 payload (sanitized) with tier Everyday Usage, window usedPercent 9 and weekly usedPercent 3, observed 2026-11-06 — but the PR describes no Ember work, so it prices nothing [6]. agent-dashboard #73 and paseo #6161 similarly prove gauges are readable without pairing them to Ember [7][8]. headroom issue 1, openbot issue 10280, orca issue 58890/PR 59160 and codex-minibar issue 96 describe the same muse usage read path (window/weekly usedPercent, tier) with no Ember reading [9][10][11][12].

## 5. Absolute-Units and Tier Evidence

aiusagelimits (re-verified Stage 4) states that the size of the Muse Code weekly limit is not published, and lists Everyday usage as 10–50 prompts every 5 hours with High 5x Everyday, Power 20x and Maximum 80x [1]. Those multiples, and the O232-scaled dollar figures derived from A1 in Stage 1 (High $138.7/month, Power $554.9/month, Maximum $2,219/month for Ember 1.1), are labelled scaled and never count as an observer. The only absolute-unit figures with tier and date remain developing-today High 100e9 per five hours and 300e9 per week (model unnamed, Stage 3) [5]. No Stage 4 source converts weighted units to Ember list dollars, and no new absolute Ember figure appeared. Per-tier measured Ember allowance therefore remains: Everyday weekly Ember 1.1 $6.40/week measured once (A1); Everyday five-hour Ember 1.0 about $1.35/window measured once (A2); High/Power/Maximum Ember measured zero times (scaled only). Spark 1.3 and Wonder readings are evidence only and were not used to price Ember.

## 6. What Did Not Qualify and Why

Masc fails the moved-gauge element (delta zero) despite naming Ember 1.0 with tokens [4]. Orca/agent-dashboard/paseo fail the named-Ember and known-work elements despite real gauges [6][7][8]. Polaris PR 148 and Usage-Monitor PR 2136 (Stage 3) fail pairing elements already documented [4][5]. Tracker pages fail for absence of any observer measurement [1]. Bluesky (403) and the r/ClaudeAI Arctic probe (422) are not-reached, not negative evidence; the browser lane was skipped per instruction, so login-wall channels (X/Threads direct, Discord) remain unsearched rather than searched-empty. The qualitative r/MuseAgent comment (weekly bar climbing slower, Stage 3) was not followed up here because Arctic queries for that subreddit were excluded by the coordination note.

## 7. Opinionated Synthesis

The bottleneck is not gauge existence: Stage 4 confirms multiple independent tools poll muse usage --json and display exact usedPercent values [6][9][12]. The bottleneck is publication of a pairing — a named Ember workload, its token count or list cost, and the before/after gauge, on a stated tier, by someone other than slopsubs. Every artefact found breaks at exactly a different joint of that chain, which strengthens the bounded-null reading: as the number of independent gauge artefacts grows (Orca, agent-dashboard, paseo, minibar, openbot, headroom), the absence of any Ember pairing looks less like a search miss in one channel and more like a genuine absence in public artefacts through 2026-12-12. The masc zero-movement result is quantitatively consistent with A2 rather than contradictory: about $0.006 against a $1.35-per-window allowance predicts roughly 0.4% of a five-hour window, below whole-percent gauge resolution. What would overturn this verdict is a single artefact of the slopsubs type from another account — muse usage output or a session log paired with Ember tokens. Until then, any per-tier Ember table beyond Everyday must be labelled scaled, and the honest answer to the headline question is that Ember 1.1 measured allowance is known only for Everyday weekly, from one observer, inside the free-API week.

## Sources

[1] aiusagelimits meta page (weekly size not published; 5x/20x/80x; Ember prices and free week) — stage4/archive/aiusagelimits-meta.html, https://aiusagelimits.com/meta-muse-usage-limits/
[2] Ember list prices as briefed and re-verified on aiusagelimits and Stage 1 Meta pricing archive — stage4/archive/aiusagelimits-meta.html
[3] fxTwitter mirror of Wang post on metering fix — stage4/archive/fxwang-2109774017574113780.json, https://api.fxtwitter.com/alexandr_wang/status/2109774017574113780
[4] Stage 3 masc/polaris/Usage-Monitor re-verification — stage3/archive/gh-masc-pr54694-api.json and stage3/README.md
[5] Stage 3 developing-today #1167/#1301 absolute units — stage3/archive/gh-devtoday-1301-comments.json and stage3/README.md
[6] Orca PR 38907 real payload Everyday 9%/3% 2026-11-06 — stage4/archive/gh-orca-pr38907.json, https://api.github.com/repos/stablyai/orca/pulls/38907
[7] agent-dashboard #73 12%/34% example — stage4/archive/gh-agentdash-73.json
[8] paseo #6161 100% left / 99% left — stage4/archive/gh-paseo-6161.json
[9] headroom #1 muse usage read path — stage4/archive/gh-headroom-1.json
[10] openbot #10280 Muse quota display request — stage4/archive/gh-openbot-10280.json
[11] orca #58890 and PR 59160 quota refresh probes — stage4/archive/gh-orca-58890.json, stage4/archive/gh-orca-pr59160.json
[12] codex-minibar #96 Muse provider request (subs_usage shape) — stage4/archive/gh-minibar-96.json
