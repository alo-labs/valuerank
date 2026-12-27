# Search plan (multi-perspective; execution = stages 1-2 archives + stage-4 fresh sweep)

| Atomic item | Search query | Type | Lens | Target |
|---|---|---|---|---|
| allowances per cell | HN "Opus 5.6 weekly limit" / "Sonnet 5.6 weekly limit" / "Claude 5.6 plan limit dollars" | web | breadth | factual |
| allowances per cell | Bluesky "Opus 5.6 weekly limit", "Sonnet 5.6 usage", "Claude Pro Opus 5.6" | web | breadth | factual |
| allowances per cell | GitHub anthropics/claude-code "Opus 5.6" / weekly-limit created 2026-12-21..27 | code | depth | canonical (primary measurements) |
| Part A changes | Anthropic launch post + Holiday 2026 promotion article + pricing/API/changelog/status | provider | depth | canonical (period-pinned primary) |
| Part A changes | HN freshness since 2026-12-17 ("Claude plan limit change December 2026" etc.) | web | breadth | factual |
| offer mechanics disputed | GitHub #119769 "still fills at about the normal rate, not half"; #119229 stuck meter | code | adversarial | contrarian |
| Reddit single-model readings | Arctic Shift r/ClaudeAI x Opus 5.6 / Sonnet 5.6 / weekly limit | web | breadth | factual (UNREACHED - host down) |
| trackers | Wokey claude-usage-limits; AI Coding Daily | web | breadth | aggregator cross-check only |

Non-HyperResearch search note: `hyperresearch research` returns NO_SEARCH under the builtin provider ("Use your agent's built-in search, then pipe URLs into fetch"); this Pi lane has no WebSearch tool, so URLs came from stage-1/2 API sweeps plus the fresh stage-4 sweep, disclosed here and in stage4/README.md.
