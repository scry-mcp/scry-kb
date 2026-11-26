**SLICE** `dx-g10-imfc-02`

**FIXED** 5

**KEPT** 0

**CHECK**
- `imfc` → `rows check --partial` exit 0 (27 entries, 605 items, open 0, faults 0)

**ALSO CHANGED** none: no row the reader left `ok` was touched. The reader's complaint (a `place` row saying "the card's Z80 writes it through register_w and data_w of the OPP" over lines that name neither) was right and identical in all five entries, so each got the same one-row fix: the quote `dosbox-x:src/hardware/imfc.cpp:8-11` was added, which states the Z80 ROM was reverse-engineered and "Ported the assembly to C++"; and "of the OPP" became "of the YM2151 device", the class that `ym2151_device::register_w` / `::data_w` at 4634 and 4639 name. New sentence, 29 words: "The card's Z80 ROM routine, ported into the host, writes it through register_w and data_w of the YM2151 device, one call for the number and one for the value." No true statement was weakened: the Z80 half was kept and given the quote that proves it.

**QUESTIONS** none about the check. One finding for the lane, outside my edit scope: the same unsupported "OF the OPP" place row repeats in 14 entries of the dictionary that belong to slice `dx-g10-imfc-01` (`0x10`, `0x11`, `0x12`, `0x14`, `0x18`, `0x19`, `0x1B`, `0x20..0x27`, `0x28..0x2F`, `0x30..0x37`, `0x38..0x3F`, `0x40..0x4F`), and the dictionary header's `title` and `covers` also call the register file an OPP while no source or document line does. `rows check` stays green on all of them; only a reader catches it.

Files left in the slice folder: `corrector/corrections.tsv`, `corrector/check-partial-after.txt`, and `review-imfc.txt` regenerated (exit 0, 2796 lines).