SLICE core-board2-02: 22 entries read. 205 verdicts in all: 92 notes and 113 `agrees` closures. I found no `unfollowed` closures, no `wrong`, no `party` and no `unreadable`.

Counts: `ok` 173, `over` 15, `agrees-no` 13, `vs` 4. The output is `reader/reader.tsv` and `reader/times.tsv` in my folder. I checked every `ok` against the cited lines and, where needed, the surrounding source, but I ran nothing. The `over` and `agrees-no` calls on the single-store rows, the `unit` of the blink counter and the two "borderline" rows are judgement calls and may deserve a second look.

Entries not `ok` (entry · row · verdict · reason):

- **`mc6845` register 0x00-0x0B, MAME note 101 (also 104 on R8) · `over`** (12 entries: R0-R9, R10 and R11; R8's is row 104): the cited lines (187, 200-201) show a zero default, not that this register falls through to the `default` case. True around: `mc6845.cpp:190-201`. All twelve carry the same reason; I list them once.
- **`chip:device:mc6845` · `agrees mame 9` · `agrees-no`**: line 138 stores a 5-bit pointer only. The "write-only" half is not shown, and note 104 says `status_r` answers a read.
- **`mc146818` 0x0C · `agrees mame 7` · `agrees-no`**: lines 117 and 123-127 show the edge and no PIE test, but not the "selected tap". The rate comes from the RS bits in `update_timer`.
- **`mc146818` 0x0C · `agrees mame 14` · `agrees-no`**: line 238 alone stores UF. "After each update cycle" is the position in the callback, outside the cited line.
- **`mc146818` 0x0D · MAME 106 · `vs`**: the class should be `differs`, not `absent`. The cited read case sets VRT to 1 after the read (line 671), which a program can observe.
- **`mc6845` 0x03 · `agrees dosbox-x 7` · `agrees-no`**: line 87 stores the width. Line 7668 only computes `hrend = hrstart + hsyncw`. Nothing cited shows no HS for a width of 0.
- **`mc6845` 0x08 · MAME 102 and 103 · `vs`** (two rows): both are `differs` notes that show no difference. Lines 81 and 301 read the interlace mode from the low two bits, which is what rows 4 and 5 say.
- **`mc6845` 0x0A · `agrees mame 6` · `agrees-no`**: lines 782-801 show the four modes only as counter-bit toggles. The counter's unit (lines 778-779) is outside the lines, so "1/16" and "1/32 field rate" are not established.
- **`mc6845` 0x0A · `agrees mame 9` · `agrees-no`**: the no-blink side of bit 6 is not cited. The arms at 782-789 hold it.
- **`mc6845` 0x0C · `agrees mame 6` and `agrees dosbox-x 6` · `agrees-no`** (two rows): both only store the start address. The row says what it is used for, and that use is outside the lines (`mc6845.cpp:483,621,831`; `vga_draw.cpp:4433`).
- **`mc6845` 0x0E · `agrees mame 4` and `agrees dosbox-x 4` · `agrees-no`** (two rows): same pattern. Both only store the cursor address, and the row's "position the cursor anywhere" is not shown.
- **`mc6845` 0x0E · `agrees dosbox-x 3` · `agrees-no`**: lines 274 and 276 return all 8 bits of each half, so the "14-bit pair" half departs. Note 201 covers that only for row 2.
- **`mc6845` 0x10 · DOSBox 201 · `over`**: "16-bit" is not in lines 278 and 280. True around: `include/vga.h:481`.
- **`mc6845` 0x10 · DOSBox 203 · `over`**: lines 385-395 do not show that this is a guest write. True around: `vga_other.cpp:380`, `write_lightpen`.
- **`mc6845` 0x10 · MAME 102 · `vs`**: should be `differs` on row 4, not `extra`. The official lines say what the pair captures, and line 757 stores a caller-supplied address instead.
- **`mc146818` 0x0E..0x3F · DOSBox 202 · `over`**: "first hard disk" and "flags" are not in lines 470-497. True around: `cmos.cpp:460`.
- **`mc146818` 0x0E..0x3F · `agrees mame 3` and `agrees dosbox-x 3` · `agrees-no`** (two rows): borderline. The arms read and write unconditionally, but nothing cited concerns the update cycle, so the "during the update cycle" half is not shown.