SLICE dx-g8-vdac-01 (dictionary `vdac`, four entries: `ibm-pc:register:0x3C6`, `0x3C7`, `0x3C8`, `0x3C9`)

FIXED 7

- `ibm-pc:register:0x3C6` row 4 (`over`): added the quote `dosbox-x:src/hardware/vga_dac.cpp:246-247`, where `read_p3c6` increments `vga.dac.hidac_counter` under `vga_enable_3C6_ramdac`; the row's "3C6 HiDAC counter" is now shown by its own lines.
- `ibm-pc:register:0x3C6` row 5 (`vs`): class changed from `extra` to `differs` naming row 2, since official line 4487-4488 speaks of the palette change on writing the mask.
- `ibm-pc:register:0x3C6` agrees dosbox-x 1 (`agrees-no`): added row 6, an `extra` note of the read's `hidac_counter++` at 246-247.
- `ibm-pc:register:0x3C8` row 8 (`over`): trimmed to "responds to two addresses"; "read or write" is doc line 4439, owned by 0x3C9's region and so not quotable in this entry.
- `ibm-pc:register:0x3C8` agrees dosbox-x 1 (`agrees-no`): added row 9, an `extra` note of the `hidac_counter` clear at 293 in `read_p3c8`.
- `ibm-pc:register:0x3C9` row 5 (`over`): trimmed to what 4444-4446 says; "three successive bytes" and "A write cycle" are doc line 4443, in 0x3C8's region.
- `ibm-pc:register:0x3C9` row 10 (`vs`): dropped the first clause, which is row 8's subject (official 4440-4441); the note keeps only the read-index copy and the palette refresh, so `extra` holds.

KEPT 0

CHECK: `vdac` rc=0 (`rows check --partial`, `TOTAL entries 4, items 142, open 0, faults 0`).

ALSO CHANGED: none. Every other `agrees`, closure and negation of the four entries was re-read against the reader's complaints (an agrees citing an effect no note covers; a note classed `extra` over a subject the document speaks of; a sentence wider than its quote); no repeat was found.

Files left in the corrector folder and the slice folder: `corrector/corrections.tsv` (seven lines, one per reader verdict), `review-vdac.txt` regenerated (516 lines, `rows review` exit 0).

QUESTIONS: one. The reader's finding on `ibm-pc:register:0x3C6` row 5 required `differs`, but the only doc row speaking of that subject is the `is` advice row 2; the checker accepts a single verdict class on an `is` row, while the writer's rule says an `is` row owes none. Should a dictionary in this shape instead split the advice line into a non-`is` `doc` row for its factual half ("palette information can be changed"), so a note of the emulator can name a row that carries a verdict? The row it touches is `ibm-pc:register:0x3C6` row 5, now `differs` row 2.