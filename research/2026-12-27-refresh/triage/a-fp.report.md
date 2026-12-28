**Verdict: B is the right fix for this release, with one design correction and four added tests. No owner card is needed for B itself.**

I ran a read-only probe against the committed snapshot and confirmed your root cause. I did not run the tests, the build or the rehearsal.

- **Stored rows:** all 36 live pages have 9 stored and 9 raw rows; the 36 `frontierphysics` rows have no `costPerTask`, and the 5 carried stubs have neither list.
- **Stored vs re-derived:** stored gives `unresolved` on 36/36; re-derived gives `confirmed-complete` on 36/36, max relative error 8.745e-4.
- **Other eight slugs:** re-derived `costPerTask` is identical to the stored value on all 36 pages, so B changes exactly one evaluation's cost per page.

### (1) B, A or C
B is right. The stored list is a cache of `weightedCostPerTask / weight` under whatever weight table existed at capture; deriving at read time removes the staleness.

- **Reject A.** `apply_aa.py:28` copies `aa-pages.json` verbatim to the snapshot, and the shared sha `7b42e371…` is recorded in `triage/f-w22-h.report.md:64,71`, `triage/v-f-w22-post.report.md:29-30` and `notes/wbs2.2-notes.md:177`. Rewriting breaks that accepted identity and leaves the trap in place.
- **Defer C** to after the release. Once readers prefer the raw list, `capture_aa.py:76-78` is harmless, so there is no reason to change the capture schema and `test_capture_aa.py:192` now.

**Design correction.** The "merge onto the stored rows' scores and token counts" premise does not hold for this snapshot. Stored rows carry only `slug`, `weightedCostPerTask`, `indexWeight`, `derivedFrom` and `costPerTask`. So define the helper narrowly:

- If the raw list is present, take cost fields from the re-derivation and carry over any other stored keys by slug.
- Never overwrite a stored `costPerTask` that has no `derivedFrom` marker; that is an AA-published value from a pre-v5.0.2 page.
- If there is no raw list, return the stored list unchanged. The existing fixtures (`tests/test_value_v3.py:54`, `tests/test_cost_diagnostics.py:28`) rely on this path.

### (2) Readers
**Switch:**
- `value_v3.py:360` — this is the defect.
- `cost_diagnostics.py:200` — `MATCHED_FAMILIES` includes `frontierPhysics` (`:61`) and the panel needs every family priced, so the matched panel is currently empty on all rows.
- `research/2026-12-27-refresh/aa/build_inputs.py:369`.
- `value_v3.py:391` — optional, for consistency. It is a no-op today because no stored row has `outputTokensPerTask`, so `componentOutputTokens` is empty before and after. Don't expect it to fix anything.

**Do not switch:**
- `capture_aa.py:100` — a digest of the file being replaced; it reads `score` only and must describe the stored bytes.
- `draft_figures.py:726` — scans stored keys for interval-like fields; cost derivation is irrelevant.
- `swing_bridge.py:27` — a raw field diff between releases. Both the stored and raw fields sit in the `tokenUse` class, so a replay state always moves them together and the helper stays consistent.
- `research/2026-12-17-ember-1-1-admission/aa/build_inputs.py:277` — historical record.

### (3) Owner rules
- **O65:** not touched. B reads no AA data and changes no capture bytes. A would not merge post-cutoff data either, but it rewrites a pinned capture, which is why I'd avoid it without a card.
- **O175:** unchanged. The tolerance at `basket.py:110` stays, and the worst residual of 8.745e-4 is inside the band and matches `basket.py:45-47`.
- **E140/O15 and O157:** rules unchanged; they finally receive their inputs. Do not loosen the O157 guard at `value_v3.py:1865`; it is what caught this.
- **AA footnote register:** untouched.
- **Weight source:** the 0.10 `frontierphysics` weight is already registered under E367 (`basket.py:39-40`).

Record the defect in `notes/decisions.md` as an engineering entry, including that the stored `indexWeight: null` rows remain in the pinned file and are superseded at read time. A card is needed only if the re-run moves an owner-facing accepted figure (see 4) or if you choose A.

### (4) Accepted outputs to re-check
- **Certainly wrong now:** `aa/missing-aa-leaves.md` (lines 8–43 print `reconciled=False relativeError=None` for the new configurations) and `aa/aa-leaves.json` (all 12 entries have `basketReconciliation.reconciled` false). Both were accepted under WBS 2.x. The component dollar values will not change, only the reconciliation fields and, in the `.md`, the reconciliation text.
- **Coverage:** `build_coverage.py` and `verify_coverage.py` are leaf-based (`verify_coverage.py:108-115`: 20/5/10 complete) and I found no dependence on basket reconciliation. Expect no change, but re-run to prove it.
- **Cost diagnostics:** any matched-panel, reversal or cost-per-solved-task output produced since the 2026-12-26 apply was computed on an empty panel. Treat it as void.
- **r249:** line 43 (nine-evaluation identity, the 24 exact plus 12 within 8.75e-4 split) is consistent with re-derivation. The exposure is every sentence checked against build outputs: admitted basket, coding share at line 44, ranked counts, `labelGate`, banded rows at line 162. None of these has been validated by a successful build; the 7.2a step-6 re-read is still fully owed.
- **E184:** observe it, don't assume it. The failed run's `4f53cda18c2baa0c` is the hash of an empty admitted list and means nothing. After the fix, compare each track's real `mainWorkload` to a14 (max `2774ca1a24867d8c`, common and aicd `9c122a3ecb672aae`) and set `E184_TRACKS` from that. `e184_check.py` stops on both an unlisted change and a stale listing.
- **Previous-release replay:** the 2026-12-17 snapshot has `critpt-v2-hard` and no `frontierphysics`, so its pages are unresolved under current code with or without B. B does not alter the bridge's "method and clock" step.

### (5) Tests beyond the two proposed
1. **Table consistency:** `set(INDEX_EVALUATION_WEIGHTS) == set(INDEX_SDLC_TASKS) | set(INDEX_RESIDUAL_TASKS)` and the weights sum to 1.0 (they do today). This is the invariant whose absence allowed the drift.
2. **Loud failure in the snapshot regression test:** every page with a raw list has exactly the nine registered slugs, each with a numeric `costPerTask`, and no raw slug is unweighted. That way an AA rename fails with a named slug rather than surfacing as O157.
3. **Helper semantics:**
   - Stored-only page returned unchanged.
   - Published `costPerTask` without `derivedFrom` is not overwritten.
   - Unregistered slug is kept without cost, preserving `test_basket.py:264-270`.
   - Extra stored keys such as `outputTokensPerTask` and `score` survive the merge.
   - The input page is not mutated, since `swing_bridge` deep-copies and diffs pages.
4. **`cost_diagnostics` red test:** a page with a stale stored `frontierphysics` row and a raw list yields a full matched panel.

Also add a sha256 pin to the snapshot regression test (`7b42e37198b0399509526483e215d4f37eac47a51b1bcc050c496e006ce30d4a`, equal to `aa/aa-pages.json`), asserting on max error ≤ 1e-3 and 36/36, so a later "fix" cannot quietly become option A.

<!-- tool calls: {"bash": 9} -->
