# Depth investigation: metering-fix-before-after-ember (convergent)

Locus: did Meta's 2026-10-12 22:31 UTC metering fix change Ember readings, or only the Muse Wonder meter?

## What the corpus holds
- Wang's post (archived, fxtwitter 2109774017574113780): "we have identified and fixed the issue that was causing the unusually fast quota usage for muse wonder and muse wonder full. you will now see much lower usage". It names Wonder and Wonder Full. It does not name Ember or Spark.
- HN 50059115 (2026-10-12, pre-fix): Muse Wonder Max-contributor prompts moved the weekly quota by 4% (High) and a Muse Code Everyday user reported 14% weekly on Wonder. Pre-fix, Wonder only, no Ember.
- The Wonder readings are flagged pre-fix and are not Ember evidence.

## Committed position
The fix is scoped to Wonder in its own words. No archived source shows an Ember gauge before and after 22:31 UTC on 2026-10-12, so the fix cannot be tested against Ember. The Ember readings in the corpus (NavHur 2026-12-08, Stage 1 A2 2026-11-16, masc 2026-11-25) all post-date the fix, so the fix is not a confound for them. Confidence: high that the fix is Wonder-scoped by its text; medium that Ember was unaffected, since no Ember pair spans the fix. This would change if Meta's changelog names Ember in the fix.
