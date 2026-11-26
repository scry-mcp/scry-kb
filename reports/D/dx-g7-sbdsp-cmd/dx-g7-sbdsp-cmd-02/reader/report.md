**SLICE** dx-g7-sbdsp-cmd-02 (dictionary sblaster-commands; dosbox-x verified against `/Users/marcos/Code/dosbox-x-presence/src/hardware/sblaster.cpp`).

Rows read: 114 (28 entries).
Closures read: 37 (agrees / unfollowed).

Verdicts: ok 138, over 3, vs 3, agrees-no 2, unfollowed-no 5.

Not ok, one line each (written to `reader/reader.tsv`):

- `sblaster:command:0x16` row 4 `over` - 2292-2293 say only "the reference byte command"; the 17h is in the see-also at 2294 (true around: datasheet:SBHWPG.raw.txt 2294).
- `sblaster:command:0x16` agrees dosbox-x 3 `agrees-no` - 2267-2268 hold a local dma.recording=false and an engine call; the 2-bit single-cycle mode and the wLength less 1 are in DSP_PrepareDMA_Old, dma.total=1+data[0]+(data[1]<<8) at sblaster.cpp:1364.
- `sblaster:command:0x80` unfollowed dosbox-x 2 `unfollowed-no` - 2271-2273 read dsp.in.data[0] and dsp.in.data[1] and combine them low then high.
- `sblaster:command:0x80` unfollowed dosbox-x 3 `unfollowed-no` - 2272 divides (1+data[0]+(data[1]<<8)) by freq, wDuration+1 sampling periods.
- `sblaster:command:0xB0..0xCF` row 11 `over` - 1949-1960 gate the register write and read on ess_extended_mode (1953, 1958), and the rest of C1h-CFh falls to "ESS: Unknown command" (1961-1965); the range is not uniformly register access.
- `sblaster:command:0xB0..0xCF` row 13 `vs` - differs shows no difference: 2337-2345 apply the bits row 3 describes; the FIFO bit's non-use is an absence, shown only by the case body 2279-2346 holding no FIFO store or reset.
- `sblaster:command:0xB0..0xCF` unfollowed dosbox-x 2 `unfollowed-no` - 2341-2345 take data[0] as bMode and data[1], data[2] as the length low then high.
- `sblaster:command:0xB0..0xCF` agrees dosbox-x 8 `agrees-no` - 2339-2341 show the A/D and 8/16-bit selection but not the wLength low and high bytes at 2342 that the row also carries.
- `sblaster:command:0xD3` row 7 `vs` - extra's subject is spoken of: doc row 5 at 2656 says on 4.xx the command has no practical effect on the output signal, so this belongs as a note on row 5, not an extra.
- `sblaster:command:0xD8` unfollowed dosbox-x 3 `unfollowed-no` - 2389-2390 queue 0xff when speaker is set and 0x00 otherwise, exactly the row.
- `sblaster:command:0xE1` unfollowed dosbox-x 3 `unfollowed-no` - 2424 queues 0x1 then 0x0 for a Sound Blaster 1.0, two bytes in that order.
- `sblaster:command:0xE8` row 2 `over` - 2527-2529 return dsp.test_register but do not show who writes it; command E4h's store is at sblaster.cpp:2507 (true around: sblaster.cpp 2506-2508).
- `sblaster:command:0x30..0x33` row 8 `vs` - differs shows no difference to row 2: the table at 255 gives 30h-33h no data byte, agreeing for 30h/31h, and the 32h/33h part and the log are an extra and row 7's subject, not a departure from row 2.

Files written: `reader/reader.tsv`, `reader/times.tsv` (start 1795614113, end 1795614560). No other file touched.