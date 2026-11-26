SLICE
dx-g10-vga_paradise-01, lane dx-g10-vga_paradise, dictionary `vga_paradise` (9 listed, 9 written), emulator DOSBox-X. Official document: Western Digital 1991 data book, section 19, "PVGA1A Video Graphics Array Device".

WRITTEN
9 entries, 118 rows (65 doc, 53 dosbox-x), 148 quotes:
`vga_paradise:register:0x3CE`, `0x3CF`, `0x09`, `0x0A`, `0x0B`, `0x0C`, `0x0D`, `0x0E`, `0x0F`.

NOT WRITTEN
None.

CHECK
`rows check .../pkg/knowledge_rows/vga_paradise.json` → exit 0 (TOTAL entries 9, items 525, open 0, faults 0; official lines 423, owned by an entry 423, owned by none 0). `rows check --partial` also exit 0. Dictionary written: `vga_paradise.json`; files in the slice folder: `review-vga_paradise.txt`, `counts.md`, `times.tsv`.

DOCUMENTS
Found and added: `PVGA1A.pdf` + `PVGA1A.raw.txt` in `~/.local/state/scry/documents/`, and its row in `../pkg/knowledge_index/datasheets.json` (maker-datasheet, ocr; captured with `pdftotext -raw` 26.10.0). URL `http://bitsavers.trailing-edge.com/components/westernDigital/_dataBooks/1991_SystemLogic_Imaging_Storage/19_PVGA1A.pdf` (the bitsavers.org path answers 404); archive copy is its Wayback snapshot. Declared programming model: 423 lines, the 8.0-8.6 Paradise register section without the scrambled DRAM addressing tables of 8.2. NEEDS-OCR: none.

OLD ENTRY WRONG
The pointer in `candidates.md` is wrong about the handlers: `vga_paradise.cpp:211` is `svga.write_p3cf = &write_p3cf_pvga1a;`, not a `port_0x3cf` function, and no `port_0x3ce` exists anywhere (line 150 is inside `FinishSetMode_PVGA1A`). Both ports are registered in `vga_gfx.cpp:253-258` and dispatched to the Paradise functions at 206-207 and 241-242. The candidate names also depart from the maker's terms: the document calls 0x09/0x0A "Address Offset A/B" (not "Bank A/B address"), and PR4 "Video Control" (not "Video monitor output control"). Two further points the lines settle: the emulator's setup write of 05H to port 3CF is not a PR5 write (it routes by whatever index is selected), and PR1's write stores bit 3 only, so the size, ROM, bus and memory-map fields are not writable.

QUESTIONS
One rule of the check looks wrong to me: an `agrees` may not cite a bare `return;` as an effect, though for a row that says a write is ignored the early return *is* the whole effect. It blocks full support for `vga_paradise:register:0x0F` row 5 ("PR0-PR4 are locked…"): the cited `locked()` predicate (vga_paradise.cpp:41) shows the unlock value, while the lines that show writes and reads being dropped (69-70, 120-121) hold only a bare return and are closed `structure`, so the verdict rests on the predicate alone.

CALLEES
Added, nothing changed: `dosbox-x:bank_setup_pvga1a` = open; `dosbox-x:VGA_SetupHandlers` = engine; `dosbox-x:VGA_SetClock` = engine; `dosbox-x:gfx` = none:macro.

Audit: one read-only `opt-postwork-auditor` pass over the review; six findings stood and were fixed (the 256KB VGA size never programmed; a dispatch line that showed no Paradise register; CA(16) outside its row's quote; "is set to 1" outside a quote; 3C1 dropped from the EGA-mode row; silent PRO-to-PR0 normalisation in two rows), plus the thin items it named.