**SLICE** dx-svc2-02 (dictionary `int33`, lane dx-svc2)

**WRITTEN** 28 of 28: `ibm-pc:call:0x33/0x00/` followed by 1C, 1D, 1E, 1F, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 2A, 2B, 2C, 2D, 2E, 2F, 30, 31, 32, 33, 34, 35, 4D, 6D.

**NOT WRITTEN** none.

**CHECK** `rows check --partial int33.json` exit 0, quoted from `check-int33.txt`. It covers 56 entries (slice 01's 28 and mine), 1210 items, 0 open, 0 faults. The review of my entries is in `review-int33.txt` and exited 0.

**DOCUMENTS** Ralf Brown's list only. None found or added, and no NEEDS-OCR.

**OLD ENTRY WRONG** none. I used the old dictionary only as the list of what to write.

**QUESTIONS**
- **0x27 rows 2 and 3 (screen mask and cursor mask, or scan line start):** the two rows give alternatives by driver version.
  - `agrees` on the stores at lines 2084 and 2085 is the only verdict the check accepts.
  - The line that shows both alternatives is where the define text cursor call stores CX and DX into those two members (lines 1869 and 1870). The check refuses it with "its lines hold no effect, only state".
  - So it is closed by a `parent` closure on entry 0x0A, and the cited lines alone do not show the scan-line alternative.
  - This is the same limit slice 01 reported for 0x1B.
- **0x1D row 4 ("the cursor will be displayed on the specified page"):** it is closed `agrees` on the store `mouse.page = reg_bl` (line 2001). The drawing code that reads the page is outside the entry, so the cited line shows the page being stored, not the cursor being drawn on it. I followed the mandate rule that a purpose row closes on the store.

**CALLEES** added, none changed: `Mouse_BeforeNewVideoMode` = engine and `Mouse_AfterNewVideoMode` = engine, also listed in the header `engine`. Entry 0x21 holds a region for `Mouse_Reset`, because slice 01's table already routes that callee to it with `shared:`.

**Audit** One read-only `opt-postwork-auditor` (sonnet) returned 6 findings, and I verified each by reading.
- Fixed:
  - 0x1D: the "BH is not used" negation now cites the whole case body.
  - 0x21 row 7: the cited range now runs to the `break` at line 2031.
  - 0x21 BX row: it was an `agrees`, but `MOUSE_BUTTONS` is defined as 3, so it is now a `differs` note citing the define at line 160.
- Kept: the two items in QUESTIONS above. Also the objection that `extra` notes name a function their cited lines do not contain; the tool attributes lines to functions, and slice 01 wrote them the same way.

Files are in `dx-svc2-02/`: `review-int33.txt`, `check-int33.txt`, `counts.md`, `times.tsv` and `work/` (the generator scripts). The dictionary and callee table are in `pkg/knowledge_rows/`.