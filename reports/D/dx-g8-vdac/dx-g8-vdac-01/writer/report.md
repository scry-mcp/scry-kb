SLICE
dx-g8-vdac-01, dictionary `vdac` (VGA DAC ports 0x3C6-0x3C9), DOSBox-X, official document found and captured.

WRITTEN
4 of 4: `vdac:register:0x3C6`, `vdac:register:0x3C7`, `vdac:register:0x3C8`, `vdac:register:0x3C9`. 21 `doc` rows, 17 DOSBox-X notes (16 `extra`, 1 `differs`), 13 `agrees`, 5 `parent`, 4 `unseen`, 3 `structure` closures.

NOT WRITTEN
None.

CHECK
`rows check --partial vdac.json`: exit 0 (4 entries, 142 items, 0 open, 0 faults). `slice_complete.py`: exit 0, "all entries written".

DOCUMENTS
Found and added to `pkg/knowledge_index/datasheets.json`: IBM Personal System/2 Hardware Interface Technical Reference, Video Subsystems, September 1992 (S42G-2193-00), bitsavers copy plus the mirrorservice archive URL; class `maker-guide`, text `ocr`, captured with `pdftotext -raw` 26.10.0 into `~/.local/state/scry/documents/IBM-Video-Subsystems-Sep92.raw.txt`. No NEEDS-OCR. The capture's register figure garbles two addresses (`03ca`, `03CS`), so the rows rest on the clean register overview and the prose.

The audit found eleven things. Two changed wording only: the `reg02` store on 0x3C6 happens only on a VGA machine (not MCGA), and the palette refresh on 0x3C6 is guarded by the mask actually changing. The rest were re-quotes or splits: the 0x3C9 undefined sentence now states only the half its own lines hold; the 0x3C8 "two addresses" sentence became its own row; the six-bit clauses left the 0x3C9 rows whose cited code does not show them (the `differs` note on row 4 still carries that subject); the read notes of 0x3C6 and 0x3C8 became `agrees` on their `read` rows; three notes gained their conditions in the quote.

OLD ENTRY WRONG
No old `vdac` dictionary exists anywhere on the machine, so there was nothing to contradict. The pointer in `candidates.md` checked out: every function and line it named (write/read handlers for the four ports) is where it said.

QUESTIONS
`unseen` is doing work it was not written for. A document statement about reset state ("the register is initialized to hex FF during a mode set") cannot be closed `agrees` against the reset store, because `VGA_SetupDAC` is not a region of the entry and the store is listed as `state`, which an `agrees` may not cite. The row (0x3C6 row 3) had to stay `is` and the item is closed `unseen`, which reads as "not examined" although it was. Adding `VGA_SetupDAC` as a region would make the entry owe every item of that function. That is the row the rule blocks.

CALLEES
Added: `dosbox-x:VGA_StartResize` = `engine`, `dosbox-x:VGA_RenderOnDemandUpTo` = `engine`. No existing decision changed.