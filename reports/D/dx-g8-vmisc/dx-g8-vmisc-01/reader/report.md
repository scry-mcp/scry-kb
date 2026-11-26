Verdicts written. Here is the report:

**SLICE** dx-g8-vmisc-01 (lane dx-g8-vmisc, dictionary vmisc)

Rows read: 40
Closures read: 9

Verdict counts: ok 37, over 10, agrees-no 2.

Every line that is not `ok`:

- `vmisc:register:0x3B0..0x3B7` row 4 — **over**: `crtc(x)` is the macro at vga_crtc.cpp 40 and the stored index is the write at 65, neither quoted; 78 alone shows only `crtc(index)` (true around: src/hardware/vga_crtc.cpp:40,65,72-79)
- `vmisc:register:0x3B0..0x3B7` row 101 — **over**: the quote is `base+i*2` with base unnamed; the concrete 03B4/03D4 and 03B5/03D5 come from 113-114 with i=2 (true around: src/hardware/vga_misc.cpp:113-126)
- `vmisc:register:0x3BA` row 101 — **over**: 68-69 clear two flags; that this is the 03BA/03DA read handler and that they are the attribute-controller and Tandy flip-flops are lines 54,66,143-144,224 (true around: src/hardware/vga_misc.cpp:54-69,143-144,224)
- `vmisc:register:0x3BA` row 103 — **over**: "which the VGAKIT check reads" is the comment at line 96, not quoted; 97-98 only fix the Tseng condition and the xor (true around: src/hardware/vga_misc.cpp:96-98)
- `vmisc:register:0x3BA` row 104 — **over**: line 66 holds the four conditions and the call, but "a polling read" is the comment at 63-65 (true around: src/hardware/vga_misc.cpp:63-66)
- `vmisc:register:0x3BA` row 106 — **over**: 113-114 test val's bit 0 and 143-144 register at `base+0xa`; that val is the Miscellaneous Output byte is line 112 (true around: src/hardware/vga_misc.cpp:104-114,143-144)
- `vmisc:register:0x3BA` row 107 — **over**: 4412-4414 show the enable test, the trigger and IRQ 9 on EGA only; "status bit 7" is set in another function, vga_misc.cpp 196 (true around: src/hardware/vga_misc.cpp:196-197)
- `vmisc:register:0x3BA` agrees dosbox-x row 1 — **agrees-no**: 54-58 and 100-101 show a handler returning retval; neither the 03BA registration (vga_misc.cpp 143-144) nor the absence of any write at 03DA/03BA is cited, and the name supplies only 03DA
- `vmisc:register:0x3C2` row 107 — **over**: 113-116 fix `base`/`free` and 143-144 the status read, but the CRT handlers at `base+i*2` the first half rests on are 118-127, not quoted (true around: src/hardware/vga_misc.cpp:113-127)
- `vmisc:register:0x3C2` agrees dosbox-x row 9 — **agrees-no**: line 164 returns `vga.misc_output` but names no port; the handler is `read_p3cc`, registered at 03CC at vga_misc.cpp 219, and the closure should quote 161-165 or 219
- `vmisc:register:0x3C8` row 1 — **over**: "Video DAC palette" is the heading at line 2669; line 2670 alone says only "Write Address R/W 03C8" (true around: datasheet:PS2-Video-Subsystems.raw.txt:2669-2670)
- `vmisc:register:0x3C8` row 101 — **over**: 290-294 return the write index, but the VGA registration of that handler at 03C8 is vga_dac.cpp 461-462 and the EGA "no DAC" is the condition at 452 (true around: src/hardware/vga_dac.cpp:452-462)

Files written: `reader/reader.tsv`, `reader/times.tsv`. No other edit, no commit.