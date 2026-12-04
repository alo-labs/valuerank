# Batch 11 report (Reddit, HN, Bluesky) - 2026-12-02

## Endpoints
| Endpoint | Status | Results | Candidates |
|---|---|---|---|
| reddit r/codex search.json | BLOCKED 403 (escalation 9) | 0 | not reachable |
| reddit r/ChatGPTPro search.json | BLOCKED 403 (esc 10) | 0 | not reachable |
| reddit r/google_antigravity search.json | BLOCKED 403 (esc 11) | 0 | not reachable |
| reddit r/MetaAI search.json | BLOCKED 403 (esc 12) | 0 | not reachable |
| reddit sitewide "Muse Ember" | BLOCKED 403 (esc 13) | 0 | not reachable |
| HN GPT-6.2 Codex limit (comments) | reached, 200 | 4 hits (nbHits 4) | 0 eligible |
| HN Antigravity quota (comments) | reached, 200 | 20 shown of nbHits 95 (page 0 only) | 0 eligible |
| HN Muse Code (comments) | reached, 200 | 20 shown of 51798 (query tokenised to generic terms); no hit mentions Muse/Ember | 0 |
| Bluesky searchPosts Codex GPT-6.2 limit | BLOCKED 403 (esc 14) | 0 | not reachable |
| Bluesky searchPosts Antigravity quota | BLOCKED 403 (esc 15) | 0 | not reachable |

Block pages were not retried or bypassed. Error bodies kept in archive (MANIFEST status NOT_ARCHIVED). HN archive sha256 values are in MANIFEST.tsv. Only page 0 of each HN query was read.

## Candidates
Eligible: none. Verdict per venue: Reddit not reached (not found by audit, unknown); HN reached, no eligible report in sampled hits; Bluesky not reached.

Ineligible near-misses (all HN, vault note `hn-comments-2026-1012-codexantigravity-quota-near-misses-ineligible`):
- ariwilson, https://news.ycombinator.com/item?id=50550861, 2026-11-18, GPT-6.2 Astra/Sol, "$1.11 per fix" / "$0.31", API list price benchmark, no plan tier/meter. Ineligible (API-cost aggregator).
- asadm, id 50568689, 2026-11-20, "ran out of codex astra quota", no tier, no figures.
- voxgen, id 50658660, 2026-11-26, Codex resets less frequent, links https://codex-resets.com/ (Part A lead).
- ez_mmk, id 50288698, 2026-10-29, Gemini 4 Argon (wrong model), "about 2 hours of usage per week".
- hackernudes, id 50284169, 2026-10-29, Gemini 3.8 Flash on AI Plus (wrong model/tier), weekly quota used in 10 minutes.
- bbtalk id 50675318 2026-11-28, no model/tier/figures; mentions Antigravity reset tracker.
- Muse Ember / Muse Code: not found on HN.

## Leads not fetched (outside batch scope)
https://codex-resets.com/ ; Antigravity reset tracker (search "antigravity reset"); github.com/google-antigravity/antigravity-cli/issues/1890 (referenced by improb, 2026-11-30, id 50697032, "Looks like it's reverted"); fairbake.dev/signature/agents/gpt-6-2-astra and gpt-6-2-sol.
