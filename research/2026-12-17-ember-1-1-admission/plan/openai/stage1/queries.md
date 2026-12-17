# Stage 1 queries (plain web search + O167 freshness), run 2026-12-17

No WebSearch tool in this Pi session; plain web search = direct fetches of provider pages plus public
search APIs below (HN Algolia, Reddit via Arctic Shift, Bluesky app.bsky, OpenAI Discourse search JSON,
GitHub search API). Every URL is in archive/MANIFEST.tsv with SHA-256.

## Provider pages fetched (freshness check, changes since 2026-11-26)
1. https://developers.openai.com/codex/pricing.md
2. https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits
3. https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers
4. https://help.openai.com/en/articles/20001106-codex-rate-card
5. https://developers.openai.com/codex/changelog.md (404)
6. https://developers.openai.com/api/docs/pricing
7. https://openai.com/index/introducing-gpt-6-3-astra/
8. https://help.openai.com/en/articles/6825453-chatgpt-release-notes
9. https://learn.chatgpt.com/docs/whats-new/gpt-63-astra.md
10. https://developers.openai.com/api/docs/models/gpt-6.3-astra
11. https://aicodingdaily.com/subscription-usage ; https://wokey.ai/codex-usage-limits

## Arctic Shift (after 2026-11-17 unless noted; 422/429 kept as not-reached evidence)
- subreddit=codex query="GPT-6.3 Astra"; query="6.3 Astra"; query="GPT-6.3" (422); query="6.3 Sol" (422); query="shared allowance December" (429 then retries 422); query="Pro 500 weekly" (422); query="6.2 Sol weekly" after=2026-11-26 (422); query="Plus weekly limit dollars" after=2026-11-26 (422)
- subreddit=ChatGPTPro query="GPT-6.3" (422)
- author=FinalEditor5344, IndividualPlus2011, daichiyukine after=2026-11-26 (first 429, retry 200)
- posts/ids + comments for 1ymfsam, 1ymt51s, 1ymha20 (mixed 422/429/200)

## Other APIs
- HN Algolia search_by_date tags=comment after 2026-11-26: "GPT-6.3 Astra" (65 hits), "Codex shared allowance", "ChatGPT Plus weekly limit"
- OpenAI community search.json: "GPT-6.3 Astra usage", "shared allowance December", "Codex weekly limit December"; topics 1411466, 1429732, 1433999, 1433255, 1433261 fetched as JSON
- GitHub search API: repo:openai/codex GPT-6.3 (321 total), repo:openai/codex weekly limit
- Bluesky api.bsky.app searchPosts since 2026-11-26: "GPT-6.3 Astra Codex", "Codex shared allowance"
