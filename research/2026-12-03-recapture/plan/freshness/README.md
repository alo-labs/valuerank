# O167 all-provider freshness check (2026-12-03)

This is a single-stage plain web search for limit, price and metering changes on every cohort provider's plans. It ran for the O223 re-capture, within 7 days of the new cutoff.

| Provider | Search | Finding |
|---|---|---|
| OpenAI (ChatGPT Plus, Pro 100/200/500) | "ChatGPT Codex usage limits change December 2026 shared allowance Plus Pro"; OpenAI help article 20001625 fetched 2026-12-03T04:54:43Z, sha256 70c98b9260c6c96bee54dfc275d501bded56f54b94b171f0e9ec9fa3a75df468 (`openai-help-20001625.html`, updated the same day) | The shared ChatGPT and Codex token allowance is still announced: "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex". No day and no per-plan sizes are given; "A small group of users may see the usage changes before December". It is not in force, so it flags nothing (O77) and stays in `announcedChanges`. |
| Anthropic (Claude Pro, Max, Ultra) | "Claude Pro Max usage limits change weekly limit December 2026" | No change since 2026-11-26. The purchased-credit expiry from 2026-12-07 is already recorded as announced. |
| Google (AI Pro, Ultra; Antigravity) | "Google AI Pro Ultra Antigravity Gemini 4 usage limits change December 2026"; cryptobriefing.com article of 2026-12-01 | Reported global reset of Gemini usage quotas on Antigravity for all users, 2026-12-01 at about 06:19 UTC, and removal of Gemini 3.8 Flash and Gemini 4 Argon from the selector. Neither model is in the cohort. The report cites a Google DeepMind lead but links no primary source. A one-time reset is not a limit, price or metering change; it is logged and changes nothing (O83, O99). O112 excludes a reading that spans a global reset; no tabulated Gemini 4 Neon reading does (the latest window ends 2026-11-30). |
| Meta (Muse Code) and OpenCode Go | "Meta Muse Code plan pricing limits change OpenCode Go limits December 2026" | No change since 2026-11-26. |
