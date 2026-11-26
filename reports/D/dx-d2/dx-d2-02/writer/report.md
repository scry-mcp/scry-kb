SLICE
dx-d2-02 of lane dx-d2: the dictionary `vectors` (DOSBox-X), keys 0x16 to 0x2B, in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d2/pkg/knowledge_rows/vectors.json`.

WRITTEN
22 entries, one per listed key, no ranged key and no `merged.tsv` needed:
`ibm-pc:vector:0x16` keyboard · `0x17` printer · `0x18` diskless boot hook · `0x19` bootstrap loader · `0x1A` time · `0x1B` control-break handler · `0x1C` system timer tick · `0x1D` video parameter table · `0x1E` diskette parameters · `0x1F` 8x8 graphics font · `0x20` terminate program · `0x21` DOS function calls · `0x22` program termination addr · `0x23` control-c handler · `0x24` critical error handler · `0x25` absolute disk read · `0x26` absolute disk write · `0x27` terminate and stay · `0x28` DOS idle interrupt · `0x29` fast console output · `0x2A` network installation · `0x2B` reserved.

73 rows in all: 48 `doc` (25 of them `on: is`, owing no verdict) and 25 `dosbox-x`. Verdicts: 17 doc rows `agrees` (22 closures), 2 `unfollowed`, 3 `differs`, 1 `absent`; besides them 21 `place` notes and one `structure` closure over the empty INT 2Ah handler. The dictionary header's `title` and `covers` were widened from 00h-15h to 00h-2Bh.

NOT WRITTEN
None. `slice_complete.py` reports all entries written (rc=0).

CHECK
`rows.sh check --partial .../vectors.json` → exit code 0 (TOTAL entries 44, items 673, open 0, faults 0). The read-only audit returned five findings; four stood and were fixed (INT 19h's read order and the dropped "Usually" hedge, INT 21h's uncited AH claim, INT 17h's condition imported from the emulator's code, INT 1Dh's copy loop lying outside the cited range); the fifth, INT 22h's citation ending one line short, had already been corrected before the audit's snapshot. I also restructured INT 20h's second row to the equivalence with INT 21/AH=00h, which its verdict actually shows, and added a second `agrees` place to INT 23h for the break detection.

DOCUMENTS
None found, none added, none missing: the official source is Ralf Brown's Interrupt List, already pinned. No `NEEDS-OCR`.

OLD ENTRY WRONG
The old list named some vectors by whichever RBIL section happened to come first, not by the vector's own meaning: 0x16 as "KEYBOARD - GET KEYSTR" (a function's title), 0x17 as "PRINTER - LPTx v5.x I" (an installation-check section), 0x20 as "Minix - SEND/RECEIVE" and 0x21 as "COMTROL HOSTESS i/ISA" (secondary users of a DOS vector). The lines give DOS as the primary meaning for 0x20 and 0x21, and the entries follow the lines.

QUESTIONS
None: no rule of the check blocked a row.

CALLEES
No decision added to or changed in `callees.json`. Two names were added to the dictionary header's `engine` list, `DOS_25Handler_Actual` and `DOS_26Handler_Actual`, because INT 25h and INT 26h hand their work to them and the `unfollowed` verdicts on those rows need the table to consider them the engine; the report says so in `counts.md`.