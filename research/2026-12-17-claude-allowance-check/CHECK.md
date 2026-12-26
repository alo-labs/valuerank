# Claude allowance measurement vs community reports (last 7 days)

Checked 2026-12-17 (Sydney afternoon). Window: reports published or with data from 2026-12-10 to 2026-12-17. Claude plans only.

Our measurement: `~/projects/agents-env/claude/research/2026-12-17-claude-allowance-measurement.md`
(OmniRoute call logs + Mac Claude Code transcripts priced at the 2026-12-04 list table, joined to weekly-% readings).

## Side by side

| Source (in window) | Plan | Weekly API-list value | $ per 1% | Multiple (x 52/12) | Data week | n |
|---|---|---:|---:|---:|---|---:|
| **Ours** | Ultra $200 | ~$1,400 ($1,280-1,580) | 12.8-15.8 | ~30x (28-34x) | Dec 8-15, Dec 15-17 | 1 account |
| Wokey gateway (updated Dec 14) | Ultra $200 | $1,974 (IQR $1,779-2,098) | ~19.7 | ~43x | Dec 7-14 | 25 accounts |
| anthropics/claude-code#116550 reporter (via vernier #40, Dec 13) | not stated (likely Ultra/Max 20x) | ~$2,450 | ~24.5 | ~53x if Ultra | Dec 11-13 | 1 |
| **Ours** | Max $100 | ~$560 ($500-650) | ~5.6 | ~24x (22-28x) | Dec 9-16 | 1 account |
| Wokey gateway (updated Dec 14) | Max $100 | $785 (IQR $741-826) | ~7.9 | ~34x | Nov 30-Dec 7 (just outside window) | 10 accounts |

Ratio Ultra/Max: ours ~2.5x (central) / 2.3x (week-1 rate); Wokey ~2.5x. Anthropic's help pages say Ultra = 10x Pro weekly, Max = 5x, so 2x.

## Verdict

1. **Direction agrees.** Every in-window source puts Claude well below the ~58x the site currently uses (SemiAnalysis, 2026-10-06), and below the 54x user-report row (2026-11-16).
2. **Our level is ~30% below the only multi-account source.** Both our plans sit at ~0.71x of Wokey's median, and below Wokey's 25th percentile. Same offset on both plans, so it looks systematic, not noise.
3. **Likely reasons for the gap** (none proven):
   - Ours is a stated lower bound: cloud threads, claude.ai and desktop use on the Ultra account are invisible (6-8 points this week). Counting from the first 9% reading gives $15.8 per 1% (~$1,580/wk), which closes about a third of the gap.
   - Wokey prices every plan at one fixed traffic split (~92% cache reads, from the week to Nov 2), not each account's own mix. A cache-heavy split changes $ per point.
   - Our week has a large Fable share ($252 of $974); our own regression says a Fable dollar spends the limit a little faster than an Opus dollar.
4. **Drain signal in December.** Issue #116550 (three reporters, no Anthropic reply as of Dec 13) says the weekly meter moves faster than in late November: one reporter ~$47 per 1% Nov 22-26 vs ~$24.50 Dec 11-13; a Max 20x user reports ~40% less work per point. That supports replacing October/November figures with fresh ones.
5. **Fable sub-cap.** Ours: at least ~$560/wk on Ultra. Nothing in the window; the most recent (mulletiq, Nov 14-27) measured ~$640 ($560-760). Consistent.
6. **gmail's unexplained Dec 14 03:03Z drop (100% -> 69%).** A Reddit report summarised Dec 12 (AGI Hunt) says weekly caps were silently restored with no announcement. Same period, possibly related; not confirmed.

Bottom line: the measurement passes the sanity check as a lower bound. It agrees with the community on direction and on the 2x-ish Ultra/Max ratio, and sits about 30% under the one multi-account median. Flag it on the site as a measured lower bound, as the inbox note proposes.

Minor: our note scales weekly to monthly by 4.35; the project convention is 52/12 (4.333). Effect is under 0.5%.

## Out of window, for context only

- WhichModelHQ (Wokey data to Nov 23): Ultra $1,570/wk (34x), Max $844 (37x).
- mulletiq (one account): Ultra $2,494/wk Sep 27-Oct 19; recheck Nov 14-27 $2,270 (lower bound). Max $1,248 Sep 22-27.
- Theo (T3), Aug 11-Nov 9: one week of only Opus 5.5 = $3,421.

## Sources

- Wokey, Claude Max & Ultra limits (updated 2026-12-14): https://wokey.ai/claude-max-limits and https://wokey.ai/claude-pro-vs-max
- claude-code-vernier issue #40 (Dec 13), citing anthropics/claude-code#116550: https://github.com/admin-aicapitalist/claude-code-vernier/issues/40
- SmartScope on #116550 (2026-12-13): https://smartscope.blog/en/blog/claude-code-weekly-usage-draining-fast-issue-116550-2026/
- AGI Hunt, silent limit reset report (2026-12-12): https://agihunt.info/en/p/1a26894015ab5db27f05f7b4031
- GrowthCab, Ultra = 2x Max weekly (updated 2026-12-15): https://www.growthcab.com/claude-max-usage-limits
- WhichModelHQ (updated 2026-12-16, data Nov 23): https://whichmodelhq.com/guides/plan-multiples-compared
- mulletiq: https://mulletiq.com/blog/claude-max-20x-vs-5x and https://mulletiq.com/blog/claude-fable-5-2-usage-limits
- FourWeekMBA on Theo's measurement: https://fourweekmba.com/ai-claude-ultra-limit-measured-at-14662-of-opus-5-5-a-month/
