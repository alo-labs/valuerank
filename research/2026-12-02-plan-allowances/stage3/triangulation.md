# DR-TRIANGULATE

Grades follow `reference/source-grading.md` (letter = source reliability, digit = information credibility). Numbers in brackets are the source numbers in `research_report.md`.

## Claims cross-checked

| Claim | Sources | Grade | Result |
|---|---|---|---|
| GPT-6.2 billing fix: limits reached 40% faster on Astra, 25% faster on Sol (2026-11-26) | OpenAI staff X post [10]; user transcription of the email [8]; >30 Bluesky reposts (not archived, discovery only) | A2 + C2 | Confirmed by an OpenAI employee post and an independent email transcription. The email text itself was not reached. |
| Plus allowance for GPT-6.2 Sol before the fix ~$11.75 per 5h | IndividualPlus2011 [1]; sukazu comment 11.70 [1]; AI Coding Daily earlier run, arithmetic $11.21-$12.02 per 5h [37]; FinalEditor5344 ~$71/week (arithmetic $11.83 per 5h at 1/6) [3] | C2 x4 | Concordant across four observers (sukazu's plan is unstated). |
| Plus allowance for GPT-6.2 Sol after the fix | IndividualPlus2011 $9.75 (11-24) then $9.40/$7.80 (11-26) [1][2]; AI Coding Daily arithmetic $8.42-$9.03 per 5h [37]; FinalEditor5344 ~$53/week [3]; Tenriffa tokens, arithmetic ~$8.4 per window [9]; egomarker $9.23-$13.33 [2] | C2-C3 | Broadly concordant in the $8-$10 per 5h band, but egomarker's spread reaches $13.33 and IndividualPlus2011 gives two different numbers ($9.75 vs $9.40) for what reads as the same pre-email measurement. Contradiction flagged. |
| GPT-6.2 Astra on Plus | IndividualPlus2011 $5.80 per 5h [2]; daichiyukine $5.88 / $5.55 per full 5h window, $36.89 weekly extrapolated [43]; AI Coding Daily weekly arithmetic $36.3-$37.3 [37] | C2 x3 | Concordant: three observers within $5.55-$5.88 per 5h and $34.8-$37.3 per week (arithmetic for IndividualPlus2011: $5.80 x 6 = $34.80). |
| Antigravity draws quota in proportion to API list price | Google blog [19] ("drawn down according to API pricing"); Kevin13 quoting `/usage` text [29]; Wokey regression [36] | A2 + C2 + D2 | Policy confirmed by Google; but Yiji_Kong [31] and ubelai [6] measured Carbon (and Argon) at 3.00x the launch price relative to Flash/Hydrogen. Contradiction: Wokey reports Carbon "charged at its full $4 / $20" (list after 2026-12-01), which equals 2x launch price, not 3x. Unresolved. |
| Google AI Pro, Gemini 4 Neon weekly value | Kevin13 $1.20 per 1% => ~$120/week (default agent, after revert) [28][29]; AI Coding Daily arithmetic $119-$157/week [37]; Wokey $92/week ($81-$106 IQR) [36]; Holtererer 21x/month (aggregator) [42] | C2 / D2-D3 | Two individual sources concordant (~$120-$157); aggregator lower. 5h: Kevin13 arithmetic $30.05, ACD arithmetic $29.8-$35.9, Wokey $24. |
| Google AI Ultra 5x, Neon | Huryn ~$2,580/month (25.8x, self-flagged undercount, likely 28-41x) [26][27]; Zydr114 ~15% weekly for ~17.5M uncached input (lower bound arithmetic >=$350/week) [33]; soupslurprdev $565/wk Gemini pool, model not named [41]; Holtererer 24x (aggregator) [42] | C2-C3 / D3 | Huryn monthly / 4.35 = ~$593/week (arithmetic), concordant with soupslurprdev's $565/wk; Zydr114 lower bound consistent. |
| Google AI Ultra 20x, Neon | ferghost1 tokens with 6.13% 5h / 4.37% weekly (arithmetic $13.36 API => ~$218/5h, ~$306/week) [35]; Wokey $1,300/week, $370/5h (aggregator, $199.99 tier inferred) [36]; Holtererer 48x (aggregator) [42] | C3 / D2-D3 | Contradiction: ferghost1's weekly-implied value is ~4x lower than Wokey's, and the issue itself says the weekly cap is only ~1.4-1.64x a 5h window. Not concordant. |
| Carbon on Ultra 20x | ubelai only [6] (Proof 2 pure Carbon; Proofs 1 and 3 mixed) | C2 | Single observer. No second observer for this cell. |
| Carbon on Google AI Pro | Jane_FK <$12 for ~27% weekly (arithmetic < $44.4/week) [30]; Jiarong_Van ~$43.5-$45.7/week (Neon->Carbon day, mixed) [32] | C3 | Concordant (~$42-$46/week) but Jiarong's day mixes models and Jane_FK's pricing basis is not stated. |
| Carbon relative weight 3.00x | Yiji_Kong [31]; ubelai [6] | C2 | Two observers agree on 3.0x vs launch price (relative, not a dollar allowance). |
| Muse Ember plan reports | none found (r/MuseCode, r/MetaMuse, r/MetaAI, HN, Bluesky, web) | - | Not found. Huryn's Muse Code figure is Muse Spark 1.3 measured Oct 1 [27]. |

## Admiralty grades for key sources
- A2: OpenAI pricing/help pages [11][12][13][14], Google Antigravity and Google One pages [15]-[22], Gemini API pricing [23] (A1: list price, confirmed by Huryn/Kevin13 quoting the same rates), Meta docs [38]-[40], OpenAI staff X post [10].
- B2: 9to5Google [24]; Google staff X post [25].
- C2: individual measurers with stated method (IndividualPlus2011, FinalEditor5344, Tenriffa, Kevin13, Huryn, ubelai, Yiji_Kong, AI Coding Daily).
- C3: single posts without method detail or with ambiguity (AppropriateRanger401, areasofsimplex, Jane_FK, Jiarong_Van, Zydr114, crwddy, ferghost1 via unarchived GitHub).
- D2/D3: aggregators and commercial gateways (Wokey, Holtererer/mypriors).

## Contradictions flagged for DR-CRITIQUE
1. IndividualPlus2011 $9.75 (11-24 post) vs $9.40 (11-26 post) for the same intermediate step.
2. Carbon metering: 3x launch price (Yiji_Kong, ubelai) vs "full $4/$20" (Wokey).
3. Ultra 20x Neon: ferghost1 vs Wokey differ ~4x on weekly value.
4. OpenAI says 6.2 Sol "should still go further" than 6.1 Sol [10]; FinalEditor5344 measured 6-9% fewer tasks than 6.1 [3]; IndividualPlus2011 says the post-fix value equals 6.1 Sol's [2].
