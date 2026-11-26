SLICE
dx-int10-03 of lane dx-int10. Dictionary `int10`, emulator dosbox-x.

WRITTEN
26 entries: 0x10/0x12, 0x10/0x12/BL=0x30, 0x10/0x13, 0x10/0x18, 0x10/0x1A, 0x10/0x1B, 0x10/0x1C, 0x10/0x1C/0x00, 0x10/0x1C/0x01, 0x10/0x1C/0x02, 0x10/0x1D, 0x10/0x4F, 0x10/0x4F/0x00 through 0x10/0x4F/0x0A, 0x10/0x50, 0x10/0x50/0x00, 0x10/0x50/0x01.

One read-only audit (opt-postwork-auditor, sonnet) read the review whole and returned two findings, both on 0x10/0x4F/0x00. I verified them against the quoted list lines and fixed both: row 9 now carries the "if capabilities bit 3 set" condition of the VBE/AF fields (list 5066-5069), and row 10 says "any mode to be used" instead of "every mode" (list 5078-5079).

NOT WRITTEN
None. The 28 dispatched keys include 0x10/0x12/0x00, 0x10/0x12/0x01 and 0x10/0x12/0x02; Ralf Brown's list gives them as one section with one BL value and three AL values, so they are written once as the ranged entry 0x10/0x12/BL=0x30, whose selector register is BL.

CHECK
int10: `rows check --partial` exit 0. TOTAL entries 104, items 4750, open 0, faults 0.

DOCUMENTS
None found, none added. No datasheet was needed, no scan was met, no NEEDS-OCR is raised. The list covers 0x12's variants, 0x13, 0x18, 0x1A, 0x1B, 0x1C and 0x1D. 0x4F, 0x50 and the children with no list section of their own are `source: emulator` with all five `searched` places filled.

OLD ENTRY WRONG
The pilot's seed entry 0x10/0x12, row 7: it said a DOS-V machine in a CJK video mode turns the cursor off first, but the code also tests `reg_ah != 0x03` (line 70). The written row carries the guard. Two other seed sentences were narrowed to what their lines show: row 1 no longer says "BL picks the function" (that is now the place row), and row 2's clause about BL 0x02 and 0x06 was dropped because the quoted lines do not show it.

QUESTIONS
None. No check rule blocked a row.

CALLEES
None added or changed by this close. The 26 the slice uses are already in `callees.json` and in the header's `engine` list: the sixteen VESA, video-state and AX CRT BIOS functions and four INT 10h helpers are `engine`, the five font lookups are `none:accessor`, and VGA_DAC_UpdateColorPalette is `writes`.

Close files in the slice folder: `review-int10.txt` (the 26 entries), `check-int10.txt`, `counts.md`, `times.tsv`.