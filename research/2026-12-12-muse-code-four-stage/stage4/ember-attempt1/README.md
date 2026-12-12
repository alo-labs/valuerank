# Stage 4 — HyperResearch (full tier, profile full): second Ember observer hunt

Verdict (one line): **No qualifying second independent observer was found** — bounded null over the channels searched and archived in this run; gauges are publicly readable (Orca/agent-dashboard/paseo) but no non-slopsubs artefact pairs a named Ember workload with gauge movement, tokens/cost, tier and date.

## Method and volume
HyperResearch 0.13.3 full pipeline run by hand (no Skill/Agent tool): router + 16 step skills read fresh per step, each subagent role (fetcher, loci analysts, depth investigators, corpus critic, drafters a/b/c, synthesizer, 4 critics, patcher, cite-checker, polish, readability) executed sequentially by the orchestrator. Tier from Step 1: full (structured, inline citations, register analyze, inference deep). Browser-lane (hyperresearch-browser-fetcher / Chrome escalation) SKIPPED per user security rule — recorded in orchestrator notes; blocked URLs logged not-reached instead. Arctic Shift not queried for r/MetaAI, r/singularity, r/MuseAgent, r/LocalLLaMA, r/opencode (Stage 3 coordination); one other-subreddit probe logged 422.
Volume: 20 archived raw fetches (MANIFEST.tsv data rows), 4 not-reached rows, 10 query groups (queries.md). Ship gate: run finish passed:true on round 2 after length expansion (1593→2688 words, structured 2000–5000); JSON saved as run-verify.json. Retractions checked: 0.

## Tier and steps run
Full tier, all 16 steps run (1 decompose → 16 readability audit) plus ship gate. Skipped with reason: Step 2.8 browser escalation lane (user rule: no real browser); chapter partition 1.5/6g (dissertation only, not full tier). Every other step produced its canonical artefact (see run/).

## Reached / not reached
Reached (relied on): GitHub API for orca PR38907 (+59160, #58890), headroom#1, agent-dashboard#60/#73, paseo#6161, openbot#10280, codex-minibar#96; fxTwitter Wang mirror; aiusagelimits meta page; Mastodon/Lobsters/YouTube/Qiita/Juejin/Velog/aiplans/wokey gap pages. Not reached: Bluesky search API 403 (x2), Arctic r/ClaudeAI 422, onehuman URL 000, discourse.meta.com DNS failure; X/Threads/Discord direct not attempted (login walls, browser lane skipped). Full log: not-reached.tsv.

## Every reading (Stage 4 new + baselines re-verified, labelled)
| Date | Observer | Tier | Model | Gauge/window | Tokens/cost | Flags | Archive |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs A1 (Stage1) | Everyday | Ember 1.1 | weekly 35→63% | $1.79 list | free-week; single obs | stage1/archive/slopsubs-commit-b41e13f9.json |
| 2026-11-16 | NavHur/slopsubs A2 (Stage1) | Everyday | Ember 1.0 | 5h 3% (~$1.35/win) | ~$0.0405 | single obs | stage1/archive/slopsubs-pr84.api.json |
| 2026-11-25 | jeong-sik/masc#54694 (Stage3) | unstated | Ember 1.0 | 5h 3→3%, wk 1→1% | ~$0.006 | zero-move bound | stage3/archive/gh-masc-pr54694-api.json |
| 2026-11-06 | stablyai/orca PR38907 (Stage4 NEW) | Everyday | not named | 5h 9%, weekly 3% | none paired | gauge-no-model, disq. | archive/gh-orca-pr38907.json |
| 2026-12-09 | agent-dashboard#73 (Stage4 NEW) | unstated | not named | 5h 12%, wk 34% ex. | none | parser example, disq. | archive/gh-agentdash-73.json |
| unstated | paseo#6161 (Stage4 NEW) | unstated | not named | 5h 100% left, wk 99% left | none | disq. | archive/gh-paseo-6161.json |
| 2026-10-27 | developing-today#1301 (Stage3) | High | not named | 100e9/5h, 300e9/wk units | weighted only | absolute, not Ember | stage3/archive/gh-devtoday-1301-comments.json |

## What Stage 4 added over Stages 1-3
First systematic sweep of the thin channels: GitHub muse-usage integrations (7 repos), Bluesky/Mastodon/Lobsters/YouTube/Threads-mirror, JP Qiita + CN Juejin + KR Velog blogs, trackers aiusagelimits/aiplans/Wokey. Added three new gauge artefacts (Orca real Everyday payload 9%/3% on 2026-11-06; agent-dashboard 12%/34%; paseo 100%/99% left) — all disqualified for missing Ember pairing — plus re-verification that aiusagelimits states weekly size not published and repeats 5x/20x/80x multipliers. No channel produced an Ember moved-gauge reading.

**A qualifying second observer (moved Ember gauge + known tokens/cost, non-slopsubs, ≥2026-10-02) was NOT found in Stage 4.**
