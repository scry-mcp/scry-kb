SLICE dx-g8-vattr-01: 8 entries read (0x3C0, 0x3C1, 0x00..0x0F, 0x10, 0x11, 0x12, 0x13, 0x14).

Rows read: 61 (42 doc, 19 emulator notes). Closures read: 31.
Verdicts: ok 76, over 4, vs 4, agrees-no 8.

Every line that is not ok:

```
vattr:register:0x3C0	102	over	(true around: dosbox-x:src/hardware/vga_attr.cpp 212-215) 185-187 test attr(disabled)&1 and never name IPAS or bit 5; 214-215 are where val&0x20 sets and clears that bit
vattr:register:0x3C0	103	over	(true around: dosbox-x:src/hardware/vga_attr.cpp 211-216) "before latching and after" is not in 211 and 216; 212 latches the index between them
vattr:register:0x3C0	104	vs	rows 1 and 9 say the register is read/write at 03C0, so reading there is their subject; this is a differs for the EGA, not an extra
vattr:register:0x3C0	105	vs	row 3 says reading Input Status Register 1 clears the flip-flop; this is a differs naming row 3, not an extra
vattr:register:0x3C0	agrees dosbox-x 5	agrees-no	236 is the data-write branch only; the index write sets the flip-flop at vga_attr.cpp:212-213, uncited, so "each write" is not shown
vattr:register:0x3C1	101	vs	row 1 gives 03C1 as the read address, so an EGA write alias there is its subject; differs naming row 1, not extra
vattr:register:0x3C1	102	vs	row 2 says a read of 03C1 returns the selected data register; on the EGA no read handler exists, so this is an absent naming row 2
vattr:register:0x00..0x0F	agrees dosbox-x 5	agrees-no	248-249 gate the store on attr(disabled)&1; no cited line ties that flag to bit 5 of the Address register (vga_attr.cpp:214-215)
vattr:register:0x00..0x0F	agrees dosbox-x 6	agrees-no	426 returns the indexed entry; no cited line names 03C1 (registration at vga_attr.cpp:451-453)
vattr:register:0x10	105	over	(true around: dosbox-x:src/hardware/vga_attr.cpp 272-274) "before it is stored" is not in 272-273; 274 stores val
vattr:register:0x10	agrees dosbox-x 10	agrees-no	428 returns mode_control; no cited line names 03C1 (registration at vga_attr.cpp:451-453)
vattr:register:0x11	agrees dosbox-x 3	agrees-no	430 returns overscan_color; no cited line names 03C1 (registration at vga_attr.cpp:451-453)
vattr:register:0x12	agrees dosbox-x 3	agrees-no	432 returns color_plane_enable; no cited line names 03C1 (registration at vga_attr.cpp:451-453)
vattr:register:0x13	agrees dosbox-x 3	agrees-no	434 returns horizontal_pel_panning; no cited line names 03C1 (registration at vga_attr.cpp:451-453)
vattr:register:0x14	102	over	(true around: dosbox-x:src/hardware/vga_attr.cpp 393-397) "a change of the register" is not in 396-397; 393 tests the inequality that makes the change
vattr:register:0x14	agrees dosbox-x 4	agrees-no	436 returns color_select; no cited line names 03C1 (registration at vga_attr.cpp:451-453)
```

Files written: `reader/reader.tsv` and `reader/times.tsv` (start 1795614643, end 1795614905). No other edits.