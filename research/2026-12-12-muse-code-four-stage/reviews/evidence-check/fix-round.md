# Fix round after the evidence check (2026-12-12, about 21:05Z)

The Ember 1.1 Max evidence check (`findings.md`) failed the combined README on four points. All four were applied to `README.md`; no other text changed.

1. Removed the A2 tier-scaled figures (High $6.75, Power $27.0, Maximum $108 per window). Five-hour readings are never scaled (brief, O80/O82); the README now says so.
2. Every A1-scaled row now says it is scaled at Meta's ratio and assumes the ratio holds for the weekly allowance (brief, O232).
3. Restored the effort and mode flags from `stage1/README.md`: A1 at `high` (clamped), contributor mode not restated; A2 at `high`, contributor mode on.
4. Corrected the coverage limits: X/Threads search was not attempted, but stage 4 fetched 15 of 16 X posts by id via the fxtwitter mirror and one Threads page; Bluesky's `public.api.bsky.app` was 403, but stage 4's `api.bsky.app` searches returned 200.

The checker found every computed figure correct and every cited archive hash matching its MANIFEST row. Per the owner's choice there is one fix round and no re-review.
