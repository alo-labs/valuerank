# Depth investigation: ember10-zero-movement-vs-small-spend (dialectical)

Locus: does the five-hour gauge move for a known small Ember 1.0 spend, or does the masc zero-movement reading contradict the 3%-per-window Stage 1 figure?

## Side A: measured move (Stage 1 A2)
- NavHur PR 84 (2026-11-16, Muse Code 1.4.20): 10 runs of about 39K input and a few hundred output tokens, the window moved 3% (about $0.04 for 10 runs, $1.35 per window).

## Side B: zero movement (masc #54694)
- muse-ember-1.0 on muse 1.4.25, 2026-11-25: requests 93,851 input, 69,980 cache read, 264 output and 91 reasoning; reviews 28,052 input, 449 output and 194 reasoning. About $0.006 at list. The gauge read window 3% and weekly 1% before and after.

## Committed position
The two readings are scoped differently. Side B's spend (about $0.006) sits below the one-point gauge resolution: on Side A's rate (about 75 points per dollar) it would move the window about 0.45 of a point, under the one-point resolution, so the masc null does not falsify A2. But the two accounts are on different Muse Code versions (1.4.20 and 1.4.25) and different workloads, so neither confirms the other. Confidence: medium. A controlled before-and-after pair at a known spend above about $0.04 from an unrelated account would settle it.
