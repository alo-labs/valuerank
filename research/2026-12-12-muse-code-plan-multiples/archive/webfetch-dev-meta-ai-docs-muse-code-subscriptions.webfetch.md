# NOT ARCHIVED (WebFetch summary)

URL: https://dev.meta.ai/docs/muse-code/subscriptions
Fetched: 2026-12-12 through the WebFetch tool (the tool returned no fetch time; the call fell between 05:50 and 06:21 UTC)
Prompt: report the last-updated date; list the four plans with price, usage text and models; quote Contributor mode text; quote any sentence on limits, allowances, metering, 200K input tokens, credits or availability; check the prices and multiples.

The text below is the WebFetch tool's returned summary, reproduced unchanged. It is not a byte-exact copy of the page.

---

**Last-updated date:** Not shown.

**Price per month:** Not listed for any plan.

**Plans**
- **Everyday Usage:** "Send 10-50 prompts every 5 hours, including image and video uploads." Models: Muse Ember, Muse Spark, Muse Wonder, and Muse Image. Also voice and web search access. 3D: Nano only.
- **High Usage:** "5x more usage than the Everyday Usage plan." Models: same as Everyday. Adds more multimodal input support. 3D: Nano and Pro.
- **Power Usage:** "20x more usage than the Everyday Usage plan." Models: Everyday's, plus Muse Wonder Full, described as "the higher-capability variant of Muse Wonder." Also early feature access and larger file uploads. 3D: Nano and Pro.
- **Maximum Usage:** "80x more usage than the Everyday Usage plan." Models: same as Power. 3D: Nano and Pro.

**Contributor mode**
- Subscriptions start with it on. The trade-off: "In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content" (truncated).
- Turning it off means future content isn't used for training. Turning it back on reverses that.
- Toggle it in `/settings` under Model. Changes apply from the next request and are saved per computer. A new computer's first interactive session turns it on and shows a notice.
- Per-run override: `--contributor-mode on|off` on `muse` or `muse exec`, or `MUSE_CONTRIBUTOR_MODE` set to 1 or 0. The flag wins if both are set.
- The toggle is hidden for pay-as-you-go users, Zero Data Retention accounts, and organizations with managed config. Under managed config, it's forced off and the flag and env var are ignored.
- Headless runs use the stored value. With no settings file, it's off. If the file exists but the setting was never saved, it can be on. Scripts should pass the flag explicitly.

**Verbatim sentences on limits, allowances, prompts, billing, credits, and availability**
- "Your plan has a five-hour allowance and a weekly allowance."
- "Both limits apply, separately from your monthly billing cycle."
- "To see your usage and reset times without starting a model turn, run:"
- "If you reach either limit, wait for it to refresh or upgrade your plan."
- "If you reach your plan's usage limit, you can upgrade to the next plan, or wait until your limit refreshes."
- "If you are on the Maximum Usage plan, you must wait for your limit to refresh."
- "Your subscription includes a usage allowance shared by the work you do in Muse Code…" (truncated)
- "3D asset creation is included in every Muse Code subscription plan and counts towards your usage allowance."
- "Usage through any additional API keys you create is billed pay-as-you-go."
- Pay-as-you-go: "billed per token consumed with your Meta Model API key."
- Credits (cancellation): "you won't receive a credit or refund unless required by law"
- "Subscription benefits and availability may vary by region."
- "Muse Wonder and Muse Wonder Full are each available in either mode on the plans that include them."
- "For the models each plan includes, see Muse Wonder availability."

Not on the page: any input-token threshold (such as over 200K), any statement that usage is consumed faster, and any separate metering sentence beyond the two billing lines above.

**Reference check**
- No limit conflicts. The 5x, 20x, and 80x multipliers match, though the page calls them "usage," not prompt counts. Everyday's 10-50 prompts per 5 hours matches.
- The page doesn't list prices, so $5, $15, $50, and $200 are unverified, not contradicted.
- The page mentions a weekly allowance but gives no figure for it.
