# Silver Bullet Deep Research (deep mode) — OpenAI plan allowances, 2026-12-17 (Stage 3 of E3 OpenAI lane)
Figures quoted; [arith] labelled. Window 2026-11-17..2026-12-17; changes since 2026-11-26.
## Part A
2026-12-11 GPT-6.3 Astra: "increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users" (S3/E1); Plus 5h messages 18-150 vs 6.2 Astra 6-50 (S1/E2). Proposed types: availability + model-scoped limit (benign, factor 3.0 vs 6.2 Astra allowance).
December shared meter: "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex" (S2/E3), measured in tokens, Instant text excluded, no sizes. Tabs merged 2026-12-14 (S4/E8). Proposed type: metering (O99, logged, no split); E4 to confirm — if ruled a limit change it splits at 2026-12-14 and GPT-6.3 x Plus Dec 12 readings would span it (AICD ~Dec 12 pre-merge; IndividualPlus Dec 12 pre-merge) leaving no post-split weekly pair either way.
GPT-6.3 Astra: "supports Fast where available and doesn't offer Ultrafast" (S9/E7). API unchanged vs 6.2 Astra ($8/$40, $0.40 cached).
## Part B
Eligible: AICD GPT-6.3 x Plus weekly (S5/E4): Low/Med/High $5.98/$7.82/$15.88 at 4%/6%/12% weekly [arith hull $120.31-$170.86/wk]. IndividualPlus2011 (S6/E5,E6): 5h $17.80 measured 2026-12-12 Plus; weekly $106.80 = observer's 5h x6 table derivation, window unstated.
Delta sweep (16 fetches: author sweeps, HN, Discourse, GH ccusage/token searches, tracker re-fetches): no new priced weekly/monthly report. GH ccusage hits are pre-Dec or token-accounting bugs without a GPT-6.3 meter tie.
## Adjudications
Q1: IndividualPlus weekly is NOT an eligible weekly report: it is a 5h measurement restated x6 by the observer (his table rule), and no measurement window is stated (O194 timing-unresolved; O82 keeps 5h in its unit). His 5h figure IS eligible as a 5h report and concords with AICD 5h ([arith] $18.62-$18.69 per 100% vs $17.80, ratio 1.05).
Q2: On hulls as recorded in data/plan_reports.json precedent (AICD one report spanning efforts, hull bounds): largest lower $120.31 <= 1.20 x $106.80 = $128.16 PASSES arithmetically, but Q1's eligibility exclusion means the cell still fails (1 firm report). On tightest-readings bounds ([arith] AICD test bounds $132.89-$138.09) it would fail concordance too (132.89 > 128.16). Either way: no admission.
Q3: No priced Pro-tier GPT-6.3 reading found (stofancy fitted denominator excluded as derived; thrhrl123/barapa %/anomaly only).
Q4: Shared meter = metering proposal (no published size change; provider says "vast majority won't need to wait longer"). Counter-case (effective limit cut for Codex-heavy users) is user-reported without provider sizes; E4/owner typing decision flagged.
## Verdict
GPT-6.3 x Plus weekly: FAILS (1 eligible). All other cells unchanged from Stage 1. Outcome line Stage 3: no new eligible report; adjudications above.
