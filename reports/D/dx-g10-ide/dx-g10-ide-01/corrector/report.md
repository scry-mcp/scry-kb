**SLICE** dx-g10-ide / dx-g10-ide-01 — dictionary `ide`, 13 entries, emulator dosbox-x.

**FIXED** 20 (13 `over`, 6 `agrees-no`, 1 `vs`), each with how it was fixed in `corrector/corrections.tsv`; `review-ide.txt` in the slice folder regenerated from the corrected dictionary.

**KEPT** 0. The one verdict whose ground was wrong is row 2 of 0x1F7: the acknowledge clause is not lost in the OCR — the form feed inside line 1213 is a page break between "interrupt" and "is", and "it is considered to be the interrupt acknowledge" is intact at 1213, with the clear at 1213-1214. The sentence was nevertheless rewritten to the document's own conditional wording ("a read while an interrupt is pending is its acknowledge, and any read clears a pending interrupt"), so it is counted as fixed rather than kept.

**CHECK** `rows check --partial` on `pkg/knowledge_rows/ide.json`: exit 0 (13 entries, 605 items, 0 open, 0 faults).

**ALSO CHANGED** no row outside the reader's list was rewritten. The collateral edits, each forced by a refuted row:
- the `unseen` closures at 9375 (0x1F1–0x1F5), 9117 (0x1F6) and 9305 (0x430) removed, because the widened quotes and the new `agrees` claim those lines and the check refuses a line both claimed and closed;
- the dictionary's official range and 0x1F7's region extended from 1209-1262 to 1209-1263, which row 12's widened quote needs;
- a new region `IDEDevice::select` in 0x1F6, the body the `agrees` on row 11 now cites at 9117.

**QUESTIONS**
1. `cited._agrees` lets a verdict cite only lines that are listed in the entry's own regions. So the five content rows could not be given the provenance the reader asked for (2944-2945, 2987, 6374 and kin): citing them faults with "its lines hold no listed item, only state". I made rows 2 of 0x1F1–0x1F5 `is`, as 0x1F6's rows 6-9 are, so they owe no verdict. Is `is` the intended answer, or should such a row carry its verdict through a region of the decoding function (`decode_address`, `update_address_registers`)?
2. `verdict.faults` requires a `differs`/`absent` note's `row` to be a doc row of the note's own entry. The Execute Diagnostics note therefore had to move to 0x1F6 (row 14, naming its row 2), leaving 0x1F7 to close 9593-9604 as `parent` for that entry. Is that the intended shape, or should `row` accept a qualified entry id?