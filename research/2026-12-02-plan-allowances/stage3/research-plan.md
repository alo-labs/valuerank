# DR-PLAN

## Mode rationale
`deep`: the output feeds a ranking decision (Plan-basis routes) where single-sourced or misattributed figures would change published scores, and evidence is known to conflict (billing-error correction on GPT-6.2, Antigravity metering disputes). Deep mode runs all nine phases with two critique cycles.

## Source classes
1. Primary provider: OpenAI Codex pricing page, OpenAI Help Center (Pro tiers, shared allowance, Codex with ChatGPT plan), OpenAI staff X posts; Google Antigravity pricing, plans docs, changelog, blog; Google One help; Google AI plans page; Gemini API pricing; Google staff X posts; Meta Model API pricing, Muse Code subscriptions docs, Meta developer blog.
2. User reports: Reddit (r/codex, r/ChatGPTPro, r/OpenAI, r/chatgptplus, r/google_antigravity, r/AntigravityGoogle, r/GeminiAI, r/Bard, r/MetaAI, r/LocalLLaMA, r/singularity) via Arctic Shift; HN Algolia; Bluesky; X via fxtwitter; Google AI developer forum and OpenAI developer community (Discourse search.json); GitHub issues; V2EX/LINUX DO.
3. Trackers/aggregators: Wokey, AI Coding Daily (flagged as aggregator or controlled benchmark).
4. News (secondary, only to date or locate primaries): 9to5Google, TestingCatalog, Bluesky news reposts.

## Search strategy
- Author sweeps of the four known observers; thread fetches with full comment trees to find second observers.
- Keyword sweeps per subreddit (Arctic Shift full-text; fell back to paged listing when full-text search timed out).
- Discourse search for model + plan + meter terms; topic fetch with all posts.
- Web search (standard and extended) for staff announcements and named observers (Huryn, AdamHoltererer).
- Every page relied on is curl-archived to archive/ with SHA-256.

## Budget
Deep mode: target >=25 sources; actual count in sources.jsonl.
