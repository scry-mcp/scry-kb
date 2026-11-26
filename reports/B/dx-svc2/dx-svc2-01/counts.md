# dx-svc2-01 counts (dictionary int33)

Entries written: 28 of 28 (0x33/0x00/0x00 to 0x33/0x00/0x1B). Not written: none.

Rows: 246 (doc 151, dosbox-x 95).
- doc rows by subject: is 48, does 12, out 47, in 39, when 5.
- dosbox-x notes by vs: place 26, extra 33, differs 35, absent 1.

Verdict closures, one per doc row and class: agrees 56, agrees with `nothing` 2, unfollowed 9. Notes `differs` and `absent` count as verdicts too (36).

Check: `rows check --partial` exit 0, entries 28, items 655, open 0, faults 0 (check-int33.txt).

Callees added (dosbox-x), none changed or removed from what was there:
engine: Mouse_ResetHardware, Mouse_Used, AUX_INT33_Takeover, DrawCursor, RestoreCursorBackground, RestoreCursorBackgroundText, SDL_ShowCursor, MOUSE_IsLocked, PIC_FullIndex, GetWheel8bit, GetWheel16bit, INT10_SetCursorShape.
open: Mouse_Read_Motion_Data, Mouse_SetMickeyPixelRate, Mouse_SetSensitivity.
shared:ibm-pc:call:0x33/0x00/0x21: Mouse_Reset (that entry is in a later slice).
none:accessor: mem_readb.
The names of the engine callees are also in the dictionary header `engine`.

Documents: Ralf Brown's list only (INTERRUP.N); none found or added; no NEEDS-OCR.

Audit: two read-only auditors (sonnet) over `rows review`, 23 findings; all fixed except one kept on purpose: 0x13 row 5 (see the final message).
