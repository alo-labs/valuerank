# O209 confirmation: r248 / v3.13.0 (a3d645ef)

One High remains; nothing else blocks the release.

## High

**H2 residue (draft-r248.src.md:92, the O230/O231 paragraph).** It renders "the Frontier Leaders ranking 8 … is below E41's floor again, so its labels are withheld (O187)". scores.json `v3Tracks.max` says otherwise (n 8 = minRows, "defined", `labelGate` null). changes-r248.md:163 shows only the count change, so the review extract hid the claim. **Fix:** freeze the counts as literals (28/7/14 at O230) and change the claim to "was below … withheld until the 2026-12-17 re-capture". Re-render the draft and both perplexity copies.

## Medium

**:179's v3.9.0 comparison is wrong as published.** O166 compares against the previous release. v3.12.0 (tag, main) published 7/31, 14/31 and 28/31. The v3.9.0 pin compares against a stale base: aicd 16 (actual 14) and common 29 (actual 28). Every status would still read "dropped", so rolling the pin is mechanical, not an owner data decision. The changelog already compares against v3.12.0. **Fix:** roll data/previous_ranking_coverage.json to v3.12.0, restore the `rankingCoverage.previous*` placeholders at :179 (they are now a hard-coded present-tense literal), regenerate, and add a ledger line.

## Low

- **:63, E253:** correct as published (a14/a14-aicd); leaving them live is right. Add `{{common:anchorVersion}}`, because the sentence names two of the three objects.
- **price_records.json `review`:** the parenthetical "(eleven banded … plus the three Claude Fable 5.2 …)" comes after "reconcile", so the Fable rows read as reconciled. Move it after "fourteen".
- **M5(c):** the bounds-only caveat is in draft:58 but not in ledger E366 (:3270) or `review`. Add it there too. In draft:58, "those six OpenAI banded rows" follows the four flat models; name them (Luna ×4, Sol ×2).

## Confirmed fixed

- **H1:** all 75 NEW sentences appear verbatim in draft-r248.md. The stale figures are gone. The perplexity draft differs only by wrapping and the omitted history.
- **H2 elsewhere:** :117, the history line, the changelog (py, json, html) and ledger E366.
- **M1:** recounted from the dual-run files: 20/29, 8/8, 0/14.
- **M2:** the route note and AGENTS.md are amended; Ember 1.1's Plan rows use the route.
- **M3:** emit_docs and methodology.md:143 read /80; :28, :79 and :91 are fixed.
- **M4:** the literals match their sources (v3.7.0 scores.json, r236, r240, r243, ledger:2976).
- **M5(a,b,d):** nine rows carry band tokens; the GPT-6.2, Terra and 6.3 rows are flat; the ledger says "compatible as captured".
- **M6, M7 (ledger), M8, E365, AGENTS.md:19.**
