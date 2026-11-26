SLICE
dx-g10-vga_ati-01, dictionary `vga_ati`, emulator dosbox-x.

WRITTEN
3 entries: `vga_ati:register:0x1CE`, `vga_ati:register:0x1CF`, `vga_ati:register:0xBB`. 13 rows, 22 quotes, 28 coverage items, all closed.

NOT WRITTEN
None. No `merged.tsv` is owed: the three keys are distinct and each has its own entry.

CHECK
`rows check --partial .../vga_ati.json` exit code 0 (items 28, open 0, faults 0).

DOCUMENTS
None found, none added, no NEEDS-OCR. The dictionary is `source: emulator` with all five `searched` places filled: MAME's `pc_vga_ati.cpp` header cites no document, amd.com has no 18800 datasheet, bitsavers holds VGA Wonder card material and Mach32/Mach64 register guides but no 18800, archive.org returned software and a VGA Wonder operation manual, and datasheetarchive.com returned only Amphenol part numbers.

OLD ENTRY WRONG
No contradiction. The old names list only the write handlers (`ATIExtIndex_Write`, `ATIExtData_Write`); the lines show both a read and a write handler at each port, and the rows record both.

QUESTIONS
`rows review` cuts a quoted line at 100 columns, so line 88 of `vga_ati.cpp` renders dangling. The stored quote holds the whole line and its digest, and `check` verifies it at the pin, but a reader of the review cannot see the tail. Is that truncation intended?

CALLEES
Added two decisions, both `engine`: `dosbox-x:IO_RegisterWriteHandler` and `dosbox-x:IO_RegisterReadHandler`. They are also listed in the dictionary's `engine`. No existing decision was changed.