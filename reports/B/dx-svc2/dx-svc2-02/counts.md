# dx-svc2-02 counts (dictionary int33)

Entries written: 28 of 28 (0x33/0x00/0x1C to 0x33/0x00/0x35, 0x4D and 0x6D). Not written: none.

Rows: 284 (doc 164, dosbox-x 120).
- doc rows: 54 with subject `is` (owe no verdict), 110 that owe one.
- dosbox-x notes by vs: place 28, differs 79, extra 8, absent 5.

Verdict closures: agrees 27 (one with `nothing`), unfollowed 2 (0x27 rows 4 and 5, the call to Mouse_Read_Motion_Data, owned by 0x0B). The rest of the verdicts are `differs` and `absent` notes.
Other closures: key 56, see-also 25, layout 13, parent 12, version 7 (other vendors' lines and a second Genius section).

Check: `rows check --partial` on int33.json exit 0, 56 entries (the 28 of slice 01 and mine), items 1210, open 0, faults 0 (check-int33.txt).

Callees added (dosbox-x), none changed: Mouse_BeforeNewVideoMode = engine, Mouse_AfterNewVideoMode = engine (also in the dictionary header `engine`).
Entry 0x21 holds a region for the function Mouse_Reset, because the table already named it `shared:` on 0x21.

Documents: Ralf Brown's list only (INTERRUP.N); none found or added; no NEEDS-OCR.

Audit: one read-only auditor (sonnet) over review-int33.txt, 6 findings. Fixed: 0x1D BH negation now cites the whole case; 0x21 row 7 cites to the break at 2031; 0x21 BX row now a `differs` note citing MOUSE_BUTTONS (defined as 3). Kept: 0x1D purpose row closed on the store; 0x27 rows 2 and 3 (see QUESTIONS); function-name attribution of extra notes (by design of the tool).
