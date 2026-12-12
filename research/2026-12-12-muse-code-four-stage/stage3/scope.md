# DR-SCOPE — Scope

Mode: deep (all phases through DR-REFINE, then DR-PACKAGE; 2 DR-CRITIQUE cycles). Research type: default.
Human checkpoint: SKIPPED — there is no user to ask in this run; recorded here per brief.
Search fallback: search-cli (`search`) not installed at start (2026-12-12T17:28Z probe); curl against public endpoints plus `gh` used instead. See run_manifest.json.

## Bounded question

What measured usage allowance does Ember 1.1 (failing that, Ember 1.0) get on each Muse Code subscription tier (Everyday $5, High $15, Power $50, Maximum $200)?

Operational goal (this stage): a SECOND independent observer — anyone other than NavHur/slopsubs and not someone repeating it — who reports a measured Muse Code plan reading for Ember 1.1 or 1.0: a weekly or five-hour gauge percentage moved by a known token count or a known list-price cost, dated 2026-10-02 or later. Absolute allowance numbers in any unit (for example the web portal's "weighted units") are also wanted, with tier and date.

## In scope

- Any public source dated 2026-10-02 or later reporting a Muse Code plan gauge (weekly or five-hour %) paired with tokens or list-price cost for Ember 1.1 or Ember 1.0, by an observer other than NavHur/slopsubs.
- Absolute allowance numbers in any unit (web-portal weighted units, tokens, dollars) with tier and date, where the source does not merely repeat slopsubs.
- Open leads left by Stage 2: developing-today/code#1167 details; jeong-sik/masc#54694; polaris PR #148; Usage-Monitor PR #2136; GitHub Discussions on muse-code-sdk / developing-today/code.
- Stage 2 coverage gaps: Reddit after 2026-10-13 via Arctic Shift subreddit-scoped searches (r/MetaAI, r/MuseAgent, r/LocalLLaMA, r/opencode, r/singularity; spaced to avoid 429); X/Threads posts reachable without login; YouTube video descriptions; V2EX; Zhihu; Japanese/Chinese blogs (Qiita, Zenn, note.com, Juejin, CSDN); usage-tracker sites (aiusagelimits, aiplans.dev and similar).
- Official Meta context needed only to judge flags (metering fix 2026-10-12 22:31 UTC; free Ember 1.1 API week 2026-12-08 to 2026-12-15; Ember list prices; tier multiples 1x/5x/20x/80x).

## Out of scope

- Re-reporting Stage 1/2 slopsubs readings A1/A2 as new findings (they are the baseline to beat).
- Calling the web portal subscription-quota endpoint or any login-gated endpoint; logging in anywhere; bypassing Cloudflare/bot challenges.
- Consumer Muse (non-Code) allowances, Model API pay-as-you-go usage, OpenCode Go / OpenRouter free routes — context only unless a source explicitly ties them to a Muse Code plan gauge.
- Converting five-hour readings to weekly/monthly. Weekly→monthly only at x52/12. Tier-multiple scaling is labelled "scaled", never a second observer.

## Assumptions (validate)

1. A qualifying reading needs: named Ember model (1.1 preferred, 1.0 acceptable), Muse Code tier or gauge window (weekly or five-hour), gauge % or delta, known tokens or list cost, date ≥2026-10-02, observer ≠ NavHur/slopsubs, not a repeat/scale of slopsubs.
2. Absolute weighted-unit limits qualify as "also wanted" even without model pairing, but do not by themselves satisfy the second-observer goal unless tied to Ember work.
3. Ember API list prices per brief: 1.0 $0.10/$0.004/$0.50 per 1M input/cached/output (>$200K input $0.30/$0.012/$1.50); 1.1 $0.07/$0.002/$0.35.
4. Flags: pre-fix if before 2026-10-12 22:31 UTC; free-week flag if 2026-12-08–2026-12-15.

## Success criteria

- Either (a) ≥1 qualifying second-observer reading with archived raw bytes, or (b) a documented null result after searching the named gap channels, with every near-miss tabled (date, observer, tier, model, gauge, tokens/cost, flags, archive file).
- Every relied-upon page archived via arch.sh; every query logged in queries.md; validation scripts run with logs under validation/.
