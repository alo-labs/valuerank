# Meta Muse Code meter re-check for E372 (WBS 4.0)

Dated note only: this page changes no route and no data file. It records
whether Meta's own published pages now document the Muse Code meter
denomination for Muse Ember 1.1 effort variants, against what ledger entry
E372 in `research/2026-12-27-refresh/PLAN.md` assumes (E372 clones the
O234 owner-reading donor at its 10.92 lower bound, with cautions that
allowances may differ by effort; the donor itself is owner-measured, not a
published Meta allowance).

URLs were taken from the prior captures in
`research/2026-12-17-ember-1-1-admission/plan/meta/stage1/` (MANIFEST.tsv
and README.md there; `meta-subscriptions.html` entry in MANIFEST.tsv, and
the `products/muse-code` URL cited in that stage's README archived pages).
`data/plan_reports.json` names the Muse Code plans/fees but contains no
`dev.meta.ai` hits; the donor route `muse-code-power-muse-ember-1-1-owner-reading`
in `data/plan_cost_routes.json` gives its `sourceUrl` as
`research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md`.

## Fetches

| Fetched (UTC) | URL | HTTP | Saved HTML | SHA-256 (HTML) | Saved headers | SHA-256 (headers) |
|---|---|---|---|---|---|---|
| 2026-12-27T07:28:12Z | https://dev.meta.ai/docs/muse-code/subscriptions | 200 | meta-subscriptions.html | ba0f0edb0d3401c7e635d7bbc1d9a3bd55873c40eb867de1c1bece47fd1b8d27 | meta-subscriptions.headers.txt | cef2538ff93af64757c56f7a02208a0f8c5e6c5b5f960fbb46603fb5504e6fca |
| 2026-12-27T07:28:13Z | https://dev.meta.ai/products/muse-code | 200 | meta-muse-code-products.html | 18ef4efd64991e670461a29277d89ac8677b45769d5a8b5667f0d124548c1351 | meta-muse-code-products.headers.txt | a3ec5a29bde82fb1ab306d5df6cf1bedbd0e99726c29dbfc24f6b0f799ed9dca |

Fetch instants are the UTC times printed immediately before each curl;
both returned HTTP 200 with no error.

## What the pages say now

Subscriptions page (`meta-subscriptions.html`): the four plans are
described only in relative terms — High at five times Everyday usage, Power
at twenty times, Maximum at eighty times. The only concrete quantity is
for Everyday: a range of prompts sendable in each five-hour window. Power
gets no prompt count, token count, dollar allowance, or per-effort figure.
The allowance section says a plan carries two separate limits, a five-hour
allowance and a weekly allowance, independent of the monthly billing
cycle, and that current use and reset times are shown by the `muse usage`
command rather than published. Shared allowance covers all Muse Code work;
no model or effort split is stated.

Products page (`meta-muse-code-products.html`): repeats the same plan
ladder and relative multiples, and the same prices (Power at $50/month).
As a short illustrative quote under 15 words: "20x more usage than the
Everyday Usage plan". No meter denomination in dollars, tokens or prompts
is published for Power, and nothing distinguishes high/xhigh/max effort.

## Verdict per page

- Subscriptions page: **unchanged** (in everything E372 depends on). The
  meter is still denominated only relatively (Power = 20x Everyday, with
  separate five-hour and weekly allowances whose sizes are not published
  for Power); Meta still does not document a dollar/token allowance or any
  per-effort split. The extracted text is materially the same as the
  2026-12-17 capture archived in stage1 (`meta-subscriptions.html`,
  fetched 2026-12-17T05:05:27Z) for all allowance wording checked.
- Products page: **unchanged**. Same relative multiples and same $50 Power
  price as previously recorded; still no published meter denomination.

## Against E372's assumptions

Nothing changed. E372 assumes Meta does not publish the Power allowance in
dollars/tokens or by effort, hence the owner-measurement donor and the
caution that allowances may differ by effort. Both pages still leave the
Power allowance unpublished except as a multiple of the vaguely-sized
Everyday allowance, so that assumption stands as of 2026-12-27T07:28Z.

Note: `test_note.py` in this directory is a targeted check (hashes in this
note match the saved files; a verdict word is present) written for this
item, not project test-suite coverage.
