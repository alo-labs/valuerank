# Synthesis conflicts (orchestrator-verified)

## Conflict 1: Is the "paid student plans do not have lower Antigravity limits" statement from Google staff?
- Draft A says: "a Google forum staff member stated on 2026-11-27 that 'paid student plans do not have lower Antigravity limits than regular AI Pro plans'" [A57].
- Draft C says: "A Google forum staff member replied that paid student plans do not have lower limits" [C49].
- Draft B says: the account Rebbanpalli_Naveen is marked `staff: false`, title "Regular" [B49].
- Source check (archived JSON discuss.ai.google.dev/t/205982.json, post by Rebbanpalli_Naveen, 2026-11-27T11:27:37Z): staff=False, moderator=False, admin=False, user_title="Regular". Text: "Thank you for the update confirming that your paid student Google AI Pro plan matches standard paid Google AI Pro limits (paid student plans do not have lower Antigravity limits than regular AI Pro plans per the Plans page)".
- **Verdict:** Draft B. The statement is by a non-staff forum account, restating Kevin13's own conclusion "per the Plans page". It is NOT a Google statement. The final report must say: no Google source states whether paid student-discount AI Pro has the same Antigravity limits as standard AI Pro; Google's Plans page distinguishes only paid plans from free/promotional trials. Both Neon × Pro reports carry the flag "student-discount Pro; equivalence to standard Pro not confirmed by Google".

## Conflict 2: Ultrafast / Fast multipliers
- All drafts agree after reconciliation: GPT-6.2 Fast 2x, Ultrafast 6x of included usage; credits Ultrafast 3x through 2027-02-28 then 6x; GPT-6 / GPT-6.1 Fast 2.5x, Ultrafast 8x. Help 20001516 is scoped to GPT-6. No conflict.

## Conflict 3: Count for Neon × Ultra 20x / 5x
- Draft B: liberal 1 / strict 0 (sizing-bug thread) for Ultra 20x; Ultra 5x conditional 1 / strict 0. Drafts A and C: Ultra 20x = 1; Ultra 5x = 1 conditional.
- **Verdict:** Report "1 independent eligible report (flags: tokens only, single-model on CLI ledger only, posted in a thread reporting a weekly-vs-5h sizing bug)" for Ultra 20x; and "0 clean; 1 conditional report (flags: uncached input only, cache-eviction anomaly)" for Ultra 5x. State the strict reading in the same line.

## Conflict 4: Japan credit expiry (Draft A only)
- Draft A adds 2026-11-13 OpenAI "Credits purchased in Japan after November 13, 2026 expire 180 days from purchase." Not in B/C; cited to an OpenAI credits help page. Keep as a Part A credits row (cuts credit lifetime, Japan only, no factor) — it is in-window and on the Plus/Pro plans' credit rules.
