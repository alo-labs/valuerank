# Stage 1: plain web search + O167 freshness check — OpenAI (2026-12-17)

Brief: `planning/ember-1-1-admission/E3-PLAN-SEARCH-BRIEF.md`. Cohort OpenAI families (efforts pool, O87):
GPT-6 Luna, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6.2 Sol, GPT-6.2 Astra, GPT-6.3 Astra (new). Plans:
ChatGPT Plus $20, Pro 100 $100, Pro 200 $200, Pro 500 $500. Report window for admission at the
2026-12-17 cutoff: [2026-11-17, 2026-12-17] (E194/E213, 30 days ending at cutoff; previous window
2026-11-03..2026-12-03). Readings dated after 2026-12-17 are queued, not admitted.

## Method and volume
Direct fetches (curl, raw bytes archived) + public search APIs (queries.md). 45 manifest rows in
archive/MANIFEST.tsv (SHA-256 verified 2026-12-17, 0 mismatches), including 422/429 not-reached
responses kept as evidence. Reached: OpenAI pricing/help/release pages, AI Coding Daily, Wokey,
Arctic Shift (intermittent 422/429, retried), HN Algolia, Bluesky api.bsky.app, OpenAI Discourse
search+topics, GitHub search API. Not reached: reddit.com directly (403 expected; mirror used),
LINUX DO/Zhihu (Cloudflare, not automated), X search (login), YouTube descriptions.

**Outcome line (Stage 1):** GPT-6.3 Astra × Plus has two candidate weekly observers (AI Coding Daily,
IndividualPlus2011) whose concordance turns on the window-stated rule (O194) — see below. All other
cells: no new in-window weekly/monthly pair found in this stage.

## Part A: changes since 2026-11-26 (O167 freshness; typed proposals per O99/O105/O111)

| Date | Plans | Models | Change (verbatim) | Type proposal | Effect |
|---|---|---|---|---|---|
| 2026-12-11 | Plus, Pro 100/200/500, Business | GPT-6.3 Astra (new) | "We're increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users" (openai.com launch post); "Access rolls out in stages to eligible Plus, Pro, Business, Enterprise, and Edu accounts" (release notes); pricing page Plus row: GPT-6.3 Astra "18-150" vs GPT-6.2 Astra "6-50" local messages/5h | availability (O105) for the model addition; limit (benign, factor 3.0 on the GPT-6.3 Astra allowance vs 6.2 Astra's, not vs other models) for the 3x raise — splits only GPT-6.3 cells (model-scoped, cf. E360) | Raises (model added + 3x) |
| 2026-12-14 | Plus, Pro, Business | all (Chat+Work merge) | "Chat and Work are now in one place … we're removing the separate Chat and Work tabs" (release notes 2026-12-14); help 20001625 (updated "1 hour ago" at fetch): "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex … Your usage for ChatGPT and Codex will be measured in tokens" with table "Plus Five-hour and weekly / Pro 100, Pro 200, and Pro 500 Weekly only" | metering (O99) — no sizes published; logged, splits nothing. If E4 treats the shared-meter effective date as a limit change it needs a model-scoped split record dated 2026-12-14; this stage proposes metering and flags the ambiguity | Cannot classify (no sizes) |
| standing (fetched 2026-12-17) | Pro 100/200/500 | GPT-6.3 Astra | "GPT-6.3 Astra supports Fast where available and doesn't offer Ultrafast" (help 9793128); "All three tiers include a weekly usage allowance shared across ChatGPT and Codex. There's no five-hour limit" | metering/availability (logged) | Ultrafast exclusion noted |
| standing | Plus | GPT-6.3 Astra, GPT-6 Luna | Pricing page: Plus model options "include GPT-6.3 Astra, GPT-6.2 Sol, and GPT-6 Luna"; Free/Go only "GPT-6 Luna at Standard speed … subject to rollout" | availability (informational) | Luna-only on Free/Go (unlisted plans) |

No OpenAI limit/price/metering announcement dated 2026-11-27..2026-12-17 other than the two above was
found in reached venues. The 2026-11-24 GPT-6.2 billing correction (already registered, E360) remains
the last split for GPT-6.2 cells. SemiAnalysis re-read (O130): last readOn 2026-12-03 in
data/plan_cost_routes.json — 14 days before 2026-12-17, inside 30 days; no new SemiAnalysis OpenAI
figures (its donors are GPT-6.1 Sol / GPT-6 Astra only). Recorded, not re-fetched here (E4 owns rereads).

## Part B: end-user reports (window 2026-11-17..2026-12-17; flags T/M/D/A/U)

| # | Observer | Date | Plan | Model | Window/unit | Quoted figures | Archive | Flags / eligibility note |
|---|---|---|---|---|---|---|---|---|
| 1 | AI Coding Daily | "Updated 5 days ago" at 2026-12-17 fetch (≈2026-12-12) | Plus ($20) | GPT-6.3 Astra | week (+5h) | Low 32% 5h / 4% wk / $5.98; Med 42% / 6% / $7.82; High 85% / 12% / $15.88 (20 prompts, meter before/after) | aicodingdaily-subscription-usage.html | A-tracker but one measured run/row (precedent: counted). Weekly hull ours: $120.31–$170.86 (see reports.json derivation) |
| 2 | IndividualPlus2011 | 2026-12-12 | Plus | GPT-6.3 Astra | 5h $17.80; week $106.80 (=5h×6, his table) | "the allowance is now 3x of Astra 6.2. 3.05x compared to my previous measurements"; table row GPT-6.3 Astra $17.8 / $106.8 / $457.71/mo(30d) | arctic-author-IndividualPlus2011.json | Weekly is his 5h×6 derivation (D for week, measured for 5h); no windowStart stated → O194 timing-unresolved for week. 5h concordant with AICD 5h (≈$18.6–18.7) but 5h never converts (O82) |
| 3 | IndividualPlus2011 (same table) | 2026-12-12 table (values carried forward) | Plus | GPT-6.2 Sol $7.80/5h, $46.80/wk; GPT-6.2 Astra $5.83/5h, $35/wk; GPT-6.1 Sol $7.80/5h; GPT-6.1 Terra $5.33/5h; GPT-6 Luna $6.50/5h | 5h/week (derived wk) | as table | same | Carry-forward of Nov readings post-correction; no new weekly measurement window stated. Recorded; not a new weekly pair |
| 4 | SlimyResearcher | 2026-12-16 | Pro 200 ("$200 subscription") | GPT-6.3 Astra High | % only | "After only 2 messages … 20% of my $200 subscription drained. In web, I barely had 5% drained even using GPT 6.3 Astra Max about 5 times" (app vs web) | arctic-codex-gpt63-astra.json (post 1ymfsam) | % only, no $/tokens → not eligible; possible accounting anomaly (app bug claim) |
| 5 | jackiejean388 | 2026-12-16 | ChatGPT Pro (tier unstated) | GPT-6.3 Astra xhigh | % only | "consumed just 5% of my weekly ChatGPT Pro limit" for 3h35m session | arctic-codex-gpt63-astra.json | T, % only → not eligible |
| 6 | trentthompson72; K_In_Vis; meerschwein98 | 2026-12-16/17 | Pro 200 (stated by K_In_Vis/meerschwein) | GPT-6.3 Astra (Medium in one) | weekly % trajectory | weekly exhausted in ~24h claim; Dec 14 30% → Dec 16 ~3% left; meter reset moving Dec 19→21 without initiation | oa-topic-1433255-unsustainable.json | % only, no $/tokens → not eligible; suggests shared-meter/reset friction post-merge, not a priced allowance |
| 7 | Wokey (aggregator) | week 2026-12-07–14 | Plus; Pro 200 | mixed real traffic | week | Plus ≈$137/wk (211 accts, $99–$168 IQR), previously $53; Pro 200 ≈$919/wk (9 accts), previously $1,095. "GPT-6.3 Astra launched with 3× higher subscription usage limits … on 2026-12-11" | wokey-codex-usage-limits.html | A+M aggregator → cross-check only (O11). Consistent with a limit raise on Plus in that week; Pro 200 down-move unannounced (O79) |

No eligible priced weekly/monthly report for GPT-6.3 Astra on Pro 100/200/500, nor for GPT-6.1 Terra,
GPT-6 Luna, GPT-6.1 Sol, GPT-6.2 Sol/Astra in this stage's new sweep (their existing routes/reports stand
per data/plan_reports.json; this stage searched for new pairs and found none beyond rows 1–2).
Arithmetic (ours, labelled): AICD weekly = $ / (wk% ± 0.5pp); 5h×6 is IndividualPlus's own table column.

## Per-cell verdicts (Stage 1) — 24 cells (6 families × 4 plans)
GPT-6.3 Astra × Plus: 1 firm eligible weekly (AICD hull $120.31–$170.86/wk ≈ $522–$742/mo ≈ 26.1–37.1×)
+ 1 timing-unresolved derived weekly (IndividualPlus $106.80). Hull-pair concordance passes
(120.31 ≤ 1.20×106.80=128.16) but O194 blocks the second report → **fails (1 firm report)** pending
Stages 2–4 search for a window-stated second observer. All other 23 cells: 0 new eligible weekly/monthly
reports in this stage; existing O45/SemiAnalysis/report routes unchanged by this stage (E4 applies).

## Correction (resumed run, 2026-12-17): in-window OpenAI readings the 2026-12-02 queue holds

The first pass of this stage did not tabulate four in-window OpenAI weekly readings that the 2026-12-02 queue
(`research/2026-12-02-plan-allowances/reports.json`) lists with windows inside this lane's 2026-11-17..2026-12-17 window.
They are added here after checking each against its archived bytes:

| # | Observer | Plan | Model | Window | Figures | Archive (sha256 checked against 2026-12-02 MANIFEST) |
|---|---|---|---|---|---|---|
| C1 | FinalEditor5344 (SearchInformed chart; post 1y753sp, 2026-11-27) | Plus | GPT-6.2 Sol, medium | 2026-11-26..27 | $53 now (whiskers ~$48–60); 2 runs of 135 tasks after the correction | `stage1/archive/12-02-searchinformed-sol-chart.jpeg` (f0fe9b64…); post JSON `arctic-author-FinalEditor5344.json` |
| C2 | AI Coding Daily (12-02 and 12-17 snapshots) | Plus | GPT-6.2 Sol, low/med/high | 2026-11-27 (row "Updated 5 days ago" at 12-02; "20 days ago" at 12-17) | $2.61 / $4.12 / $5.78 at 5% / 8% / 10% weekly | `stage1/archive/aicodingdaily-2026-12-02-snapshot.html` (1ae87c91…) |
| C3 | FinalEditor5344 (SearchInformed chart; post 1y8h9ix, 2026-11-29) | Plus | GPT-6.2 Astra, medium | 2026-11-28..29 | $39 now (whiskers ~$35–43); 3 runs of 63 tasks | `stage1/archive/12-02-searchinformed-astra-chart.jpeg` (6c7bd148…) |
| C4 | AI Coding Daily (12-02 snapshot) | Plus | GPT-6.2 Astra, medium/high | 2026-11-27 | $7.26 / $13.07 at 20% / 35% weekly | `stage1/archive/aicodingdaily-2026-12-02-snapshot.html` |

Verification: C1 and C3 charts match the post text (the post states "$71 at launch and about $53 now"; the chart labels
"$53" and "$39"). C2 and C4 rows are the same numbers in the 12-02 and 12-17 snapshots (the 12-17 snapshot has the
relative stamp "20 days ago" for the GPT-6.2 rows, i.e. 2026-11-27 on the 12-17 clock).
Arithmetic [arith]: C1 and C2 concord (largest lower 48.0 ≤ 1.20 × smallest upper 60.00? 48.0 ≤ 72.0 yes; ratio 0.80);
C3 and C4 concord (35.41 ≤ 1.20 × 37.88 = 45.46; ratio 0.94).

Build check (read-only): `evaluate` at 2026-12-17 gives GPT-6.2 Sol and GPT-6.2 Astra on ChatGPT Plus `passes`, each with
two admitting observers (AI Coding Daily; FinalEditor5344 (SearchInformed)).

**Also found on re-read: the AI Coding Daily "OpenAI: $100/mo plan" section (Pro 100).** It lists GPT-6.2 Sol, GPT-6.2 Astra,
GPT-6.1 Terra and GPT-6 Luna with weekly percentages and API dollars for 20 prompts. It is the same tracker as row 1 and
has the same single-run, one-observer character. Its rows are "Updated 29 days ago" (GPT-6.2 Sol/Astra on the 12-17 clock =
2026-11-18, inside the window but **before the 2026-11-24 correction and the 2026-11-26 re-measure**) and "Updated 44 days ago"
(Terra/Luna = 2026-11-03, outside the window). The Sol/Astra rows are pre-correction, so they are **not admitted** (they describe
a plan allowance that OpenAI later cut; pre-correction readings describe an allowance OpenAI later cut, so they are not used for the corrected allowance). Terra/Luna
are outside the window. No GPT-6.3 Astra row is on the Pro 100 section.

## Corrected per-cell verdict (stage 1, after this correction)

- GPT-6.2 Sol × ChatGPT Plus: **2 eligible weekly observers (AI Coding Daily, FinalEditor5344/SearchInformed), concordant (0.80)**: pass. Previously stated as "not tabulated".
- GPT-6.2 Astra × ChatGPT Plus: **2 eligible weekly observers, concordant (0.94)**: pass.
- GPT-6.3 Astra × ChatGPT Plus: still one firm weekly observer (AI Coding Daily, 2026-12-12); IndividualPlus2011's
  $106.80 weekly is his 5h×6 table value, timing-unresolved (O194) → fail. Stage 4 candidate #67711 is not admitted (Part B1 of the stage-4 README).
- All other 21 cells: unchanged from the stage-1 verdicts.
