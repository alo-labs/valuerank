# NOT ARCHIVED (WebFetch summary) - SECONDARY SOURCE (aggregator; quotes third-party end users)

URL: https://o-mega.ai/articles/muse-code-pricing-2026-plans-limits-wonder-full-access
Fetched: 2026-12-12 through the WebFetch tool, two calls (no fetch time returned; between 05:50 and 06:21 UTC). The second call read from character offset 100000; the summary of the first call states that the article text was 120000 characters long.
Prompt (call 1): report the article date; any end-user measurement of a Muse Code plan meter, quoted with plan tier, model, window and figures; whether each is the author's own test or a secondary figure; the Muse Code limit figures and their attribution.
Prompt (call 2): the same measurement question for the rest of the article, and any sentence that a Muse Code request over 200K input tokens uses the plan's usage faster.

The text below is the WebFetch tool's returned summaries, reproduced unchanged, one block per call. It is not a byte-exact copy of the page.

---

## Call 1

**Article date:** "16 October 2026". The page also shows "Updated 4 December 2026".

**Coverage:** The text I received stops mid-section 8.2, so later sections were not visible.

**End-user meter measurements: yes.** All are secondary figures. Author's own test: none found. The article's own numbers are labelled as arithmetic, estimates or inference. Quotes are verbatim fragments.

1. **$5 Everyday; model not stated; current and weekly windows.** Unnamed developer on Hacker News, Oct 12 (secondary). Figures: "52% of the current window used" and "17% of the week", after "three small requests". Weekly reset: "the weekly reset set for October 18 at 8:00 PM".

2. **$15 High; Muse Wonder ("Max-contributor" as quoted); weekly window.** Unnamed subscriber on Hacker News, Oct 12 (secondary). "two somewhat small prompts with Muse Wonder Max-contributor used 4% of my weekly quota". Four percent of the week for two prompts.

3. **$50 Power; Muse Wonder and Wonder Full; Standard mode; Muse Code 1.4.7; medium effort.** Kingy AI, Oct 12 (secondary). The article says Kingy "recorded how much each accepted job moved the two meters". Points (five-hour / weekly):
   - Pagination utility: Wonder +1 / +0; Wonder Full +3 / +1
   - Invoice reconciliation CLI: Wonder +2 / +1; Wonder Full +4 / +1
   - Three-stage task tracker: Wonder +6 / +2; Wonder Full +15 / +5
   - Article caveat: readings "may also include the faulty metering".

4. **$15 High; Muse Spark 1.3; Standard mode; five-hour and weekly windows.** Paweł Huryn, Oct 3 (secondary). "the five-hour meter rise 22 points while the weekly meter rose 6". "one percent of the weekly meter bought about $0.32 of Muse Spark 1.3 at API prices". At API rates, roughly $10 per five-hour window and $32 per week.

5. **Same plan, Contributor mode (Huryn, Oct 3, secondary).** "the same percent bought about 12 times more tokens". The article converts this to about 114x the plan's price (margin "plus or minus 33") versus 9.3x in Standard mode. It calls this "one careful run rather than a panel".

**Qualitative only, no meter figures:**
- An unnamed $50 Power tester called limits "okay-ish" but "not too generous" (Hacker News).
- A MindStudio writer got rate-limit errors soon after taking the $50 tier, then again after moving to $200.
- Matthew Berman's video, as summarized by the article, describes quick limit hits on $50 and $200.
- An early reply to Wang's post showed a usage screenshot captioned "Not fixed. This is after reset."

**Excluded:** Artificial Analysis per-task token and dollar costs (benchmark API runs, not plan meters), and Kingy's run times.

**Derived, not measured:** the "about one-third" weekly-to-five-hour ratio; "a week holds roughly three full five-hour windows"; "about six prompts per window"; Power's $555 month (scaled from Huryn's High figure); the High $140 month (labelled "measured" but scaled from a one-percent reading); the worked example's "around 40% used".

**Timing:** All the Hacker News posts above are timed 18:05–20:49 UTC on Oct 12. Wang's 22:31 UTC post says Meta "identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full".

**Muse Code limit figures and attribution:**
- Everyday: "10-50 prompts every 5 hours" (Meta product page).
- High 5x, Power 20x, Maximum 80x (Meta product page, checked Oct 16). Meta for Developers: "an 80x limit over the Everyday Usage plan and the same five-hour and weekly resets".
- Aug 31: "High offered 3x the Everyday allowance and Power 10x" (Subscription Insider).
- Sept 21 archive: "already listed High at 5x and Power at 20x the Everyday allowance" (Internet Archive). The article found no Meta announcement of that change.
- Windows: "the last-seen 5-hour and weekly windows without spending a prompt" (Meta changelog 1.4.0).
- Weekly cap: "Meta mentions a weekly reset but publishes no weekly cap" (the article's own statement; no size given).
- Expiry: "expires at the end of each period and does not roll over or accumulate" (Meta Model API terms).
- API rate limits, not plan limits: "3,000 RPM, 4M TPM" (Wonder) and "150 RPM, 3M TPM" (Contributor) (Meta pricing and rate limits page).
- Everyday weekly range "about 30-150 prompts" is the article's own estimate, not Meta's.

[WebFetch note: this page's text is 120000 characters long and the answer above covers only characters 0 to 100000; the final 20000 were not read.]

## Call 2 (characters from 100000)

Four measurements appear in this part, none clearly from an individual subscriber. Quotes are split where needed to stay under 125 characters.

1. "Wonder Full drew two to three times Wonder's allowance in independent tests." (Sec. 9.1). Source not named here; plan tier not stated; model Wonder Full vs. Wonder; window not stated; date not stated; figure 2–3× Wonder's allowance (a ratio, not a percent, dollars or tokens).

2. "almost 15 million tokens read per average Muse Code task with Wonder" and "well under 100,000 written" (Sec. 9.2). Source: Artificial Analysis (named; no link here); plan tier not stated; doesn't say subscription or API; model Wonder; per average task, no time window; just under 15M tokens read; under 100K written. The article says "Reading, not writing, is where the allowance goes."

3. "in Standard mode, the measured usage per dollar on Muse Code was a quarter of Claude Pro's" (Sec. 11.1, solo developers). Source not named here; plan tier not stated (the paragraph compares $15 and $50 plans); model not stated; window not stated; date not stated; figure one-quarter of Claude Pro's per-dollar usage.

4. "That shrinks the subscription allowance (to about a twelfth in the one careful public measurement)" (Sec. 11.1, client work). Source "the one careful public measurement," unnamed here; plan tier, model, window and date not stated; figure about 1/12 of the allowance; baseline implied to be Contributor mode.

Not meter readings: "roughly twelvefold" (Contributor multiplier), "five-fold range" and "the multiples doubled" are unsourced assertions. The 81%, 68–88%, 60% and $4/$20 figures are survey, harness or API numbers. Window arithmetic and the Sunday reset describe structure, not usage. No percent-of-limit readings appear.

- Over-200K-input-token sentence: none found.
- Muse Ember: not mentioned in this part.
- Coverage: the part stops mid-sentence in section 12, so later content isn't covered.
