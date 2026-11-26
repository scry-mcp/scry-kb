SLICE: dx-g8-vmisc-01 (lane dx-g8-vmisc, dictionary vmisc)

FIXED: 12 (all 12 lines of `reader.tsv` that were not `ok`)

- `vmisc:register:0x3B0..0x3B7` row 4 — quote widened to vga_crtc.cpp 40, 65, 72-79: the `crtc` macro and the store `crtc(index)=(uint8_t)val` now sit beside the read that returns it.
- `vmisc:register:0x3B0..0x3B7` row 101 — 123-126 replaced by 113-116 and 118-126: base 03B0/03D0, `first=last=2` and the loop at `base+i*2` give the concrete 03B4/03D4 and 03B5/03D5.
- `vmisc:register:0x3BA` row 101 — quotes now 54, 66, 68-69 and 143-144: the handler, the attribute-controller comment, the two clears and the registration at `base+0xa`.
- `vmisc:register:0x3BA` row 103 — widened from 97-98 to 96-98, the VGAKIT comment now quoted.
- `vmisc:register:0x3BA` row 104 — widened from 66 to 63-66, the polling-read comment now quoted.
- `vmisc:register:0x3BA` row 106 — widened from 113-114 to 112-114, line 112 shows `val` is stored as the Miscellaneous Output byte.
- `vmisc:register:0x3BA` row 107 — added vga_misc.cpp 196-197 (read_p3c2 sets status bit 7 on `vret_triggered`); the trigger and IRQ 9 remain from vga_draw.cpp.
- `vmisc:register:0x3BA` agrees dosbox-x row 1 — added structure closure vga_misc.cpp 143-144, the read handler registered only as a read at 03BA/03DA.
- `vmisc:register:0x3C2` row 107 — added vga_misc.cpp 118-127, the CRT handlers at `base+i*2` its first half rests on.
- `vmisc:register:0x3C2` agrees dosbox-x row 9 — closure moved from 164 to 161-165 (`read_p3cc` returns `vga.misc_output`), plus structure closure 219, its registration at 03CC.
- `vmisc:register:0x3C8` row 1 — widened from 2670 to 2669-2670 (heading plus the Write Address row); 2669 added to the dictionary's official lines and to the entry's region.
- `vmisc:register:0x3C8` row 101 — added vga_dac.cpp 452-462, the VGA/MCGA-only condition and the registration of `read_p3c8` at 03C8 beside the EGA path.

KEPT: 0

CHECK: vmisc `rows check --partial` rc=0 (entries 5, items 275, open 0, faults 0; official lines 89, owned 89)

ALSO CHANGED: none — every row I touched is one the reader refuted. The only non-row edits support those fixes: the 2669 heading added to `official` and to the 0x3C8 region, and the two structure closures above. `callees.json` is byte-identical (sha 27ad7633...).

QUESTIONS: none on the rules. One observation: for `0x3BA` row 1 the reader offered "the 143-144 registration or the absence of any write at 03DA/03BA"; I cited the registration (a structure closure, since `IO_RegisterReadHandler` is `engine` and cannot carry an `agrees`), while the absence of a write handler at those ports is still not quotable within the 12-line limit — the body that would show it (`VGA_SetupMisc`, 212-229) is not one of the entry's regions.