SLICE
dx-g8-vcrtc-01 (lane dx-g8-vcrtc, dictionary vcrtc), all 27 listed entries.

FIXED (13)
- 0x3D4 row 5 / agrees at line 65: dropped the closure; added dosbox-x `differs` row 5 (row 9) quoting 65 and 88. Line 65 stores all eight bits and line 88 switches on `crtc(index)` unmasked, so bits 7-5 also select the register.
- 0x19 row 4: class changed to `extra`, `row` removed. No doc row speaks of reading an unlisted index.
- 0x00 row 2: sentence reworded to the lines ("a character counter counts the character clock; comparators compare the register value with the horizontal character width"), not "horizontal character count".
- 0x03 row 2: quote split into 3150-3160 and 3161-3171 (the skew figure), region and header official range extended to 3171.
- 0x06 row 3: quote widened to 3233-3236, where "the 8 low-order bits" is written.
- 0x07 row 3: class `extra` -> `differs` row 2; LC8 is the documented bit and the store happens before the read-only check.
- 0x09 row 5: class `extra` -> `differs` row 1; the VGA half is row 2's, the EGA half departs from DSC bit 7.
- 0x0A row 4: class `extra` -> `differs` row 1; the clear-enables half is documented, other architectures depart from bit 5 disabling the cursor.
- 0x11 row 6: added quote 3425-3435 for the interrupt fields the sentence names.
- 0x11 row 7: class `extra` -> `differs` row 4; bits 7 and 4 are rows 1 and 4, the EGA IRQ 9 deactivation departs.
- 0x12 row 3: quote widened to 3450-3454, where "minus 1" is written.
- 0x17 row 2: quote split into 3537-3546 and 3547-3549 (byte mode when set), region and header official range extended to 3549.
- 0x17 row 4: added quote 3601-3605 for the bit-2 HRS clause.

KEPT (0)

CHECK
vcrtc: `rows check --partial` rc=0 (TOTAL entries 27, items 647, open 0, faults 0).

ALSO CHANGED
None. Only reader-refuted rows and the official ranges/region that those rows' widened quotes required.

Deliverables in the corrector folder: `corrections.tsv`. Regenerated `review-vcrtc.txt` in the slice folder. Callee table untouched.

QUESTIONS
The reader's remedy for 0x07 row 3 says "differs naming that row", meaning entry 0x11 row 1. The tool forbids a note from naming another entry's doc row (`verdict.py`: "names row X, which is no `doc` row of the entry"), so I named 0x07 row 2, the LC8 row of the same entry. Same constraint shaped 0x09 and 0x11, where the departing half was tied to the local doc row instead of the cross-entry row the reader cited.