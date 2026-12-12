# Stage 3 — Silver Bullet Deep Research (deep, default): second Ember observer hunt

Verdict (one line): **No qualifying second independent observer was found** — bounded null within the channels searched and archived in this run (see not-reached list); the masc Ember 1.0 zero-movement session is the closest independent observation but does not meet the moved-gauge test.

Mode: deep, all phases through DR-REFINE then DR-PACKAGE, 2 DR-CRITIQUE cycles. Human checkpoint skipped (no user to ask; recorded in scope.md, handoff.md, decision-record.md). Search-cli (`search`) was not installed, so retrieval fell back to curl against public endpoints plus the gh CLI (recorded in run_manifest.json). All outputs stay under this stage3 directory.

## Method and volume

- Re-verified Stage 2 open leads first-hand (developing-today/code#1167/#1301, jeong-sik/masc PR #54694, luxdotdev/polaris PR #148, Simple-With-Us/Usage-Monitor PR #2136), then searched Stage 2 gap channels: Arctic Shift Reddit after 2026-10-13 (r/MuseAgent, r/LocalLLaMA, r/opencode OK; r/MetaAI, r/singularity 422 timeouts), GitHub Discussions (muse-code-sdk none; developing-today/code pre-2024 only), YouTube search pages (consumer/OpenRouter titles only), V2EX, Zhihu (403), Qiita/Zenn/note.com/Juejin/CSDN, Mastodon, HN Algolia, Bing/DuckDuckGo, aiusagelimits/aiplans.dev, official Meta pages + Wang fxTwitter mirror.
- Volume: 27 archived raw fetches (MANIFEST.tsv, 27 data rows), 10 not-reached URLs (not-reached.tsv), 20 query groups (queries.md rows 0-20), 12 registered sources, 14 evidence rows, 101 extracted claims (13 supported verbatim, 3 needs_review author-checked, rest paraphrase/method sentences). Retrieval notes with working detail: retrieval_notes.md. Full analysis: research_report.md + decision-record.md.
- Rules honoured: five-hour never converted; weekly x52/12 only (no weekly Ember conversion needed this run); tier multiples labelled scaled, never concordance; pre-fix flag = before 2026-10-12 22:31 UTC; free-week flag = 2026-12-08..12-15; portal subscription-quota endpoint NOT called (needs login); no logins, no bot-challenge bypass; no cookies/tokens printed or saved (one archived comment contains a redacted payment fragment in raw bytes only — not quoted here).

## Sources reached (relied on)

GitHub API/HTML for masc#54694, developing-today#1167/#1301, polaris#148, Usage-Monitor#2136, exporter source; dev.meta.ai pricing + product pages; fxTwitter Wang mirror; aiusagelimits meta page; Arctic Shift MuseAgent/LocalLLaMA/opencode JSON; Mastodon musecode tag; HN Algolia JSON. Plus no-gauge gap pages archived (Qiita, Zenn, note, Juejin, CSDN shell, YouTube x2, Bing, V2EX home, aiplans home) — listed in MANIFEST.tsv.

## Sources not reached

Arctic Shift r/MetaAI + r/singularity (422 timeout, x3 attempts incl. critique retry); Zhihu search (403); V2EX topics search API (404); DuckDuckGo HTML (202 challenge, not bypassed); GitHub code-search API unauthenticated (401; gh search used instead); aiusagelimits guessed paths /muse-code/ + /meta-muse/ (404; correct /meta-muse-usage-limits/ reached); X/Threads direct (login wall, not attempted). Full log: not-reached.tsv.

## Every reading found in this run

Stage 1 slopsubs A1/A2 are baseline only and are NOT re-listed as new Stage 3 readings. Masc list-cost equivalents use brief Ember 1.0 prices (requests+reviews ≈ $0.006; requests only ≈ $0.003) — derived here, labelled derived.

| Date | Observer | Tier | Model | Gauge & window | Tokens / cost | Flags | Archive file |
|---|---|---|---|---|---|---|---|
| 2026-11-25 | jeong-sik (masc PR #54694) | unstated (no tier string in body/comments) | Ember 1.0 (muse 1.4.25) | 5h 3% → 3% (delta 0); weekly 1% → 1% (delta 0) | Req input 93851 (cache 69980), out 264+reason 91; reviews input 28052, out 449+194; ≈$0.006 list combined | post-fix; not free-week; ZERO-MOVEMENT bound, not moved-gauge | archive/gh-masc-pr54694-api.json |
| 2026-12-09 (PR) | luxdotdev Polaris (PR #148) | Everyday | Ember 1.1 (one turn) | Both windows shown; no before/after pair | single turn, tokens not paired to gauge in PR | free-week window (verify date; PR 2026-12-09) | archive/gh-polaris-pr148-api.json |
| 2026-10-27 00:03 CDT | dezren39 / developing-today (pooled fleet acct) | High | not named | 5h 1.02% (1023570000/100000000000); weekly 8.83% (26484231500/300000000000) | weighted units only; no tokens | post-fix; absolute-units evidence, NOT Ember | archive/gh-devtoday-1301-comments.json (+1167) |
| 2026-12-02..08 window (payload 2026-12-08T07:35:35Z) | Simple-With-Us Usage-Monitor (PR #2136) | unstated | not named | 5h 0% used (100% remaining); weekly 64% used | no work/tokens described | FREE-WEEK flag; no model | archive/gh-usage-monitor-pr2136-api.json |
| 2026-12-09 | Wren-Assistant, r/MuseAgent via Arctic Shift | unstated | Ember 1.1 implied | "weekly bar climbing slower" — qualitative | none | qualitative only | archive/as-museagent-ember-probe.json |

## Validation (validation/ logs)

validate_report.py PASS; verify_citations.py --lenient PASS (12/12 URLs); phase_gate.py PASS (all phases); verify_claim_support.py --strict FAIL disclosed (exit 1: 64 unsupported uncited method/intro sentences, 0 contradicted, 3 needs_review author-checked in report Limitations; 13 core claims supported word-for-word). Logs: validation/validate_report.log, verify_citations.log, verify_claim_support.log, claim_support_report.md, phase_gate.log.

**A qualifying second observer (moved Ember gauge + known tokens/cost, non-slopsubs, ≥2026-10-02) was NOT found in this run.**

## Coordinator review of the Ember 1.1 Max run (17:40Z): fail, moving up to Haiku Max

- **Medium:** `verify_claim_support.py --strict` fails. 64 uncited sentences are unsupported and 3 claims need review. The skill allows up to 3 repair loops and says a run must not be reported as verified while the gate fails; this run only disclosed the failure.
- **Medium:** Arctic Shift searches for r/MetaAI and r/singularity were not reached (422 timeouts). Narrower date slices (week-long `after`/`before` windows) and a smaller `limit` were not tried.
- **Low:** the r/MuseAgent Wren-Assistant comment ("weekly bar climbing slower", 2026-12-09) was not followed up: author history, the parent thread, and whether any numbers were posted.
- The rest passes: rules kept, bounded null stated, sources archived. New detail from developing-today #1301: High has 100e9 weighted units per five hours and 300e9 per week.
