# Lane A working notes (scratch)
- report.md Tier A rows: lines 15-126 (112 rows; 107 inventory blocks + 5 appendix rows 122-126).
- inventory.md Tier A blocks: 30..3197 (107 blocks). Parsed in work/A/inv_blocks.json; per-row map work/A/mapping.json.
- Row 122 HarnessRouter: NOT in inventory.md; entry only in d9-gaps.md line 5 (lane file). Record in not-found list.
- Rows 123-126 (Firment, AI Tech Insights, Product Compass, VulcanBench): in inventory.md known-only list ~line 10962-10981.
- Verify verdicts: parsed by heading and by owner name (verify-community*.md use numbered owner headings).
- CORRECTED Tier A entries (verify files): see work/A/corrections.txt (to be built).

## Progress (lane A)
- Row numbering: [k] = k-th Tier A row of report.md (line 14+k). Rows [1]-[107] map to inventory Tier A blocks (mapping.json); [108] HarnessRouter (d9-gaps.md only); [109]-[112] known-only appendix (inventory.md ~L10962-10981; verify-boards-2.md).
- Read all 107 blocks' top fields (work/A/show.py). Still to confirm before writing: dates for [4],[2],[38],[39],[41],[43],[54],[55],[59],[65],[70],[71],[82],[90],[91],[110],[111]; model names [5],[10],[11],[22],[33],[34],[51],[64],[82],[88],[111]; harness names [6],[9],[10],[26],[39],[68],[79],[86],[88],[110],[111].
- CORRECTED (Tier A, verify files): [11] Freehand, [13] Harness-Bench (Qihoo360), [31] What Does a Harness Buy, [37] Builder.io, [38] Composio, [41] Factory, [44] Snyk Evo, [45] aaronjmars, [46] adeotek (partial), [51] Benzi ($ row), [52] BlaidddDrwg, [57] dwivedi (table row), [59] Factory+Bito (Factory URL 404; Bito arm confirmed), [43] Kimchi (part 2), [5] OpenBench (location), [66] d1-m4ss (rounding), [67] Prism-Shadow, [68] tufantunc, [88] raphaeldelors, [93] senna-lang.
- Rule: "(corrected)" appended after the corrected field value; Checked column copied from report.md unchanged.
- Sells rule: entry text "not stated in lane file - treat as no" -> "not stated" (never "no").

## Decisions (lane A)
- Benchmark cell: [short name](primary URL). Short name = report/inventory title shortened at the first " — " or " (" where it helps; never truncated mid-word.
- Publisher: organisation/person only (strip "(sells ...)", "(repo owner)", "(personal)", dates).
- Date: as stated in entry; blank where entry gives none.
- Harnesses: names, up to 8, then "+N more".
- Models: model names used; "(same model)" / "(different models)" per entry's same-model verdict (not the report's 'same model: yes' wording alone).
- Size: stated tasks x runs; "not stated" if none.
- Headline: one complete sentence <25 words, raw quote with ... allowed, numbers unchanged.
- Sells: copy entry's sells verdict: yes (which) / no / not stated.
- Checked: copy report.md value verbatim; append "(corrected)" only where verify CORRECTED applies to the row (not for report "corrected" wording? -> see note).
- Known-only/appendix rows (123-126) and HarnessRouter (122): read from verify-boards-2.md / d9-gaps.md / inventory known list.

## Final (lane A)
- Output: tables-A.md (header + 112 rows + closing notes). Validated: 9 cells/row; headlines <25 words; Checked = report.md (+ "(corrected)" on 20 verify-CORRECTED rows); sells values only yes(...)/no/not stated/unclear/no evidence.
- Captures cited: and-01 (row 2), adv-02 (row 4), adv-08 (row 23). INDEX checked at end (no new Tier A capture).
- Scratch only under work/A/.
