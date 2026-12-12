# NOT ARCHIVED (WebFetch summary)

URL: https://dev.meta.ai/docs/pricing-rate-limits
Fetched: 2026-12-12 through the WebFetch tool, three calls (no fetch time returned; between 05:50 and 06:21 UTC)
Calls: (1) rate tables and Contributor/Standard columns against the brief's figures; (2) every sentence containing 'free', 'Ember 1.1', '1.1', 'December 15' or '2026'; (3) the Muse Ember 1.1 rate table, the rate-limit rows and any Muse Code subscription sentence.

The text below is the WebFetch tool's returned summaries, reproduced unchanged, one block per call. It is not a byte-exact copy of the page.

---

## Call 1

**Last-updated date:** Not shown. The only dates are for the Muse Ember 1.1 free window, ending December 15, 2026.

**Muse Wonder (`muse-wonder-1.0`)**
Columns: "Contributor mode (per 1M tokens)" / "Standard mode (per 1M tokens)"
- "Cached input": "Not available" / "$0.20"
- "Input": "Not available" / "$4.00"
- "Output": "Not available" / "$20.00"

**Muse Spark (`muse-spark-1.3` Standard, `muse-spark-1.3-contributor` Contributor)**
Columns: "Contributor mode (per 1M tokens)" / "Standard mode (per 1M tokens)"
- "Cached input": "$0.002" / "$0.15"
- "Input": "$0.10" / "$1.25"
- "Output": "$0.20" / "$4.25"

The same table also covers muse-spark-1.2 and muse-spark-1.1 (Standard only) and muse-spark-1.2-contributor.

**Muse Ember (`muse-ember-1.0`)**: Standard only, so there is no Contributor column. The table splits by input size instead.
Columns: "Up to 200K input tokens (per 1M tokens)" / "Over 200K input tokens (per 1M tokens)"
- "Cached input": "$0.004" / "$0.012"
- "Input": "$0.10" / "$0.30"
- "Output": "$0.50" / "$1.50"

**Input-token tier**
- "the input tokens in your API request set the tier, cached tokens included"
- "When a request continues a stored conversation with `previous_response_id`, its input includes that conversation."

**Muse Code subscriptions**
- "or in Muse Code with a monthly subscription."
- "subscriptions default to Contributor mode, and you can turn it on or off in settings"
- "Muse Code plans, an alternative to pay-as-you-go"

**Usage metering**
- "Muse Voice Transcribe is billed by audio processed, metered in whole seconds."
- "Audio time is billed as a separate line item from token usage, rounded down to whole seconds"
- "Token usage counts only your input and output tokens."
- "those injected tokens are not billed and are excluded from the token counts reported in your `usage`"
- "A request that returns `n` images is billed for `n` images."
- "images that fail to generate, or that are removed by safety filtering before they're returned, aren't counted."
- "Each video request is billed for at least 50 frames, so a clip or tracking range shorter than 50 frames is billed as 50."
- "The response's `usage.video_frames_processed` reports the frames billed for that request."

**Differences from your figures:** None. All five match the page once mapped by row label. You listed input / cached / output, while the page lists cached input first.

---

## Call 2

All five terms match, so no "none found" entries are needed. Everything below sits under "Model pricing" except the "Rate limits" table.

**Under "Muse Spark"**
- "Models: `muse-spark-1.3`, `muse-spark-1.2`, and `muse-spark-1.1` in Standard mode; …" (excerpt). Matches: "1.1"
- "Muse Spark 1.1 is Standard mode only." Matches: "1.1"

**Under "Muse Ember"**
- "Models: `muse-ember-1.1` and `muse-ember-1.0`, in Standard mode only." Matches: "1.1"
- Callout: "Muse Ember 1.1 is free through December 15". Matches: "free", "Ember 1.1", "1.1", "December 15"
- "Muse Ember 1.1 (`muse-ember-1.1`) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026." Matches: "free", "Ember 1.1", "1.1", "December 15", "2026"
- "While it's free, `muse-ember-1.1` is rate limited to 150 RPM and 3,000,000 TPM." Matches: "free", "1.1"
- "Muse Ember 1.1 has no long-context rates: it charges the same rate at any context length." Matches: "Ember 1.1", "1.1"
- "Muse Ember 1.1 (`muse-ember-1.1`) rates:" (lead-in above the pricing table). Matches: "Ember 1.1", "1.1"

**Under "Token pricing notes"**
- "No long-context premium on Muse Wonder, Muse Spark, and Muse Ember 1.1: you pay the same rate…" (excerpt). Matches: "Ember 1.1", "1.1"

**"Rate limits" table (cells, not sentences)**
- "`muse-spark-1.1`". Matches: "1.1"
- "`muse-ember-1.1`". Matches: "1.1"

---

## Call 3

**Muse Ember 1.1 rate table**
- Column headers: "Usage" and "Standard mode (per 1M tokens)"
- Row "Cached input": "$0.002"
- Row "Input": "$0.07"
- Row "Output": "$0.35"

**"Rate limits" table rows**
- Column headers: "Model", "Requests per minute (RPM)", "Tokens per minute (TPM)", "Other limits"
- "`muse-ember-1.1`", "150", "3,000,000", last cell empty
- "`muse-ember-1.0`", "3,000", "4,000,000", last cell empty

**Free-period sentence**
"Muse Ember 1.1 (`muse-ember-1.1`) is free on Model API from December 8 until 11:59pm Pacific Time on December 15, 2026."

**Muse Code subscriptions:** none found. The page does not tie muse-ember-1.1 to Muse Code subscriptions.
