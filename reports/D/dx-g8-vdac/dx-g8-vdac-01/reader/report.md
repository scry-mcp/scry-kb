`SLICE dx-g8-vdac-01` — dictionary `vdac`, entries `ibm-pc:register:0x3C6`, `0x3C7`, `0x3C8`, `0x3C9`.

Rows read: 38. Closures read: 11. Verdicts: ok 42, over 3, vs 2, agrees-no 2.

Not `ok`:

- `ibm-pc:register:0x3C6` row 4 `over` — the quote shows `IS_VGA_ARCH` and `hidac_counter>3` but not that reads of 3C6 feed that counter; true around: `src/hardware/vga_dac.cpp:246-247` (under `vga_enable_3C6_ramdac`).
- `ibm-pc:register:0x3C6` row 5 `vs` — its subject, a palette change on writing the mask, is spoken of by official line 4487-4488 ("Palette information can be changed as a result"), so `extra` is the wrong class.
- `ibm-pc:register:0x3C6` agrees dosbox-x 1 `agrees-no` — 243-250 also do `vga.dac.hidac_counter++` at 246-247 when `vga_enable_3C6_ramdac`, a read effect row 1 does not say and no note of the entry covers it (0x3C7 and 0x3C9 each note the same counter clear).
- `ibm-pc:register:0x3C8` row 8 `over` — "one for each access type" needs "read or write", which is document line 4439, outside the quote and outside this entry's regions (it sits in 0x3C9's 4439-4441); true around: `IBM-Video-Subsystems-Sep92.raw.txt:4438-4439`.
- `ibm-pc:register:0x3C8` agrees dosbox-x 1 `agrees-no` — 293-294 clear `vga.dac.hidac_counter` at 293 before returning `write_index`, an extra read effect row 1 does not say and no note of this entry covers (0x3C7 note 6 and 0x3C9 note 12 note the same clear).
- `ibm-pc:register:0x3C9` row 5 `over` — "three successive bytes" and "A write cycle" come from document line 4443, which the quote 4444-4446 does not contain and which sits in 0x3C8's region; true around: `IBM-Video-Subsystems-Sep92.raw.txt:4443-4446`.
- `ibm-pc:register:0x3C9` row 10 `vs` — the first clause, the write advancing the write index, is row 8's subject (official line 4440-4441); only the copy into the read index and the refresh are unspoken, so `extra` is the wrong class.

Written in the reader folder: `reader.tsv` (49 verdict lines), `times.tsv` (start and end).