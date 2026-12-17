# Evidence digest (step 9; no claims-*.json existed, built from full note bodies read in steps 3-8)

### Atomic item: Muse Code plan terms and tier multiples
- Four plans Everyday/High/Power/Maximum; High 5x, Power 20x, Maximum 80x Everyday; Everyday 10-50 prompts every 5 hours (consensus)
  > "Send 10-50 prompts every 5 hours" / "5x more usage than the Everyday Usage plan" / "20x more usage than the Everyday Usage plan" / "80x more usage than the Everyday Usage plan"
  [subscriptions-meta-model-api]
- Both allowances apply separately from monthly billing (consensus)
  > "Your plan has a five-hour allowance and a weekly allowance. Both limits apply, separately from your monthly billing cycle."
  [subscriptions-meta-model-api]
- Shared allowance now includes video creation (2026-12-17 snapshot)
  > "Your subscription includes a usage allowance shared by the work you do in Muse Code, including coding, image generation, video creation and 3D asset creation."
  [subscriptions-meta-model-api]
- Fees Everyday $5.00, High $15.00, Power $50.00, Maximum $200.00 per month (first-party product page archive, run 2)
  > product page fee table as archived in stage4/archive/dev-meta-products-muse-code.html
  [subscriptions-meta-model-api]

### Atomic item: Ember 1.1 measured allowances (A1)
- Weekly gauge 35% to 63% (28 points) on 2026-12-08, 44 sessions, 150.8M cached + 7.9M fresh in, 2.68M out = $1.79 list, so a week holds about $6.40 on Everyday
  > "Ember 1.1 (2026-12-08) was read off the weekly gauge instead: 44 review sessions, which Muse Code clamped to high effort, moved it 28 points (35% to 63%) while reading 150.8M cached and 7.9M fresh input tokens and writing 2.68M output and reasoning. That is $1.79 at list price ($0.07/$0.35, cache reads $0.002), so a week holds about $6.40 of Ember 1.1 on Everyday."
  [slopsubs-plans] [172]
- Higher tiers assumed to scale by multiples from one subscription
  > "These came from one subscription; the higher tiers are assumed to scale by their published multiples."
  [slopsubs-plans]

### Atomic item: Ember 1.0 five-hour allowance (A2)
- 2026-11-16: 10 runs at high used 3% of the 5-hour window; full window about $1.30-1.35 of Ember (reports.json point $1.35, cache unknown)
  > "On 2026-11-16 we ran one prompt (about 39K input tokens, a few hundred output) at high effort with contributor mode on... Ember: 10 runs used 3%. At list price ($0.16, $0.05 and $0.004 a run), a full window holds about $5 of Wonder, $25 of Spark and $1.30 of Ember."
  [slopsubs-plans] [84]
- Weekly gauge rose a third as fast as the window in Wonder sessions (context only; no Ember weekly conversion taken)
  > "The weekly gauge rose a third as fast as the window, both in these runs and in two Wonder review sessions (30% of the window, 10% of the week each), so a week is three windows"
  [slopsubs-plans]

### Atomic item: Owner O234 Power reading
- Five readings overlap at $126-139/week; monthly $546-602 at x52/12; multiple 10.92-12.05x vs $50
  > "All ranges overlap at $126-139/week." / "Weekly allowance ~ $132 API-equivalent (range $126-139)."
  [owner-muse-power-value-2026-12-17]
- Carry-over inference: post-upgrade-only ranges do not overlap
  > "Counting all usage since 07:59Z they overlap ($126-139), so the weekly meter carried the Everyday usage over in absolute terms."
  [owner-muse-power-value-2026-12-17]

### Atomic item: API list rates (denominator arithmetic)
- Ember 1.1 cached $0.002 / input $0.07 / output $0.35 per 1M, no long-context premium; Ember 1.0 tiered $0.004/$0.10/$0.50 and $0.012/$0.30/$1.50
  > "Muse Ember 1.1 (muse-ember-1.1) rates: Cached input $0.002, Input $0.07, Output $0.35" / "Muse Ember 1.0 ... Cached input $0.004 / $0.012, Input $0.10 / $0.30, Output $0.50 / $1.50"
  [pricing-and-rate-limits-meta-model-api]

### Atomic item: changes since 2026-11-26
- Changelog Dec 8 and Dec 16 sections: CLI release notes only, no limit/price/metering announcement
  > "muse usage shows your subscription allowance (window and weekly use, reset times, tier)"
  [changelog-meta-model-api]
- Ember 1.1 introduced in Muse Code 2026-12-07 blog (already recorded A9 in 2026-12-12 record)
  > "Today we're introducing Muse Ember 1.1 in Muse Code and on Meta Model API."
  [build-for-everyday-coding-and-agent-workflows-with-muse-ember-11]

### Contested pairs (from contradiction graph)
- Weekly cap exists [subscriptions-meta-model-api] vs five-hour-only tracker descriptions [muse-code-pricing-plans-5200-subscriptions-or-pay-as-you-go].
- Scaled caps as chart values [172] vs assumed-not-measured [slopsubs-plans] [owner-muse-power-value-2026-12-17].
