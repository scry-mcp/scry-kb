SLICE dx-g8-vseq-01

rows read: 48
closures read: 24

Verdict counts: ok 46, over 9, wrong 1, agrees-no 16, unfollowed-no 0, vs 0, party 0, unreadable 0.

Every line that is not ok:

```
vseq:register:0x3C5  2  over  2798-2799 give "All registers within the sequencer are read/write" but not the address register selecting one (true around: datasheet:IBM-PS2-Video-Subsystems-42G2193.raw.txt:2814-2817)
vseq:register:0x3C5  104  over  273 and 276 are the two registrations; "on VGA machines" is the guard at 274, not cited (true around: dosbox-x:src/hardware/vga_seq.cpp:274-277)
vseq:register:0x3C4  102  wrong  the note says bit 3 reads back, but 74 and 76 mask Tseng with 0x07, which clears bit 3; the latch store is 86, not cited
vseq:register:0x3C4  103  over  272 and 275 are the registrations; "on VGA machines" is the guard at 274, not cited (true around: dosbox-x:src/hardware/vga_seq.cpp:274-277)
vseq:register:0x3C4  agrees dosbox-x 2  agrees-no  86 stores the index; no cited line names port 03C4 (272/275) or the dispatch on seq(index) at 145
vseq:register:0x00  1  over  2827-2828 give read/write, index 00 and 03C5; the name Reset is the heading 2826, not cited (true around: datasheet:IBM-PS2-Video-Subsystems-42G2193.raw.txt:2826)
vseq:register:0x00  agrees dosbox-x 2  agrees-no  148 only stores the byte; no line clears or halts the sequencer (IS_RESET at include/vga.h:1004 is never used)
vseq:register:0x00  agrees dosbox-x 4  agrees-no  148 only stores the byte; no line performs the asynchronous clear and halt or gates it on bits 1-0
vseq:register:0x00  agrees dosbox-x 1  agrees-no  247 is the read only; the write 148, the case label 246 and the registration 275-276 are not cited
vseq:register:0x01  1  over  2848-2849 give read/write, index 01 and 03C5; the name Clocking Mode is the heading 2847, not cited (true around: datasheet:IBM-PS2-Video-Subsystems-42G2193.raw.txt:2847)
vseq:register:0x01  agrees dosbox-x 3  agrees-no  155 only stores; nothing in the tree reads bit 4 (0x10) of clocking_mode, so the every-fourth load is not shown
vseq:register:0x01  agrees dosbox-x 5  agrees-no  155 only stores; the master-clock divide is vga_draw.cpp:7609-7611, not cited
vseq:register:0x01  agrees dosbox-x 6  agrees-no  155 only stores; the every-other load is vga_draw.cpp:8137 and 8154, not cited
vseq:register:0x01  agrees dosbox-x 8  agrees-no  155 only stores; the 8/9 dot clocks are vga_draw.cpp:7603, not cited
vseq:register:0x01  agrees dosbox-x 2  agrees-no  155 only stores; the blanking is vga_seq.cpp:160-161, not cited, and the bandwidth is not modelled
vseq:register:0x01  agrees dosbox-x 1  agrees-no  250 is the read only; the write 155, the case label 249 and the registration 275-276 are not cited
vseq:register:0x02  1  over  2904-2905 give read/write, index 02 and 03C5; the name Map Mask is the heading 2903, not cited (true around: datasheet:IBM-PS2-Video-Subsystems-42G2193.raw.txt:2903)
vseq:register:0x02  agrees dosbox-x 2  agrees-no  177-179 set the mask and the full_map_mask table; the mask applied at vga_memory.cpp:338 and the all-maps write at 653 are not cited
vseq:register:0x02  agrees dosbox-x 1  agrees-no  253 is the read only; the write 177, the case label 252 and the registration 275-276 are not cited
vseq:register:0x03  1  over  2932-2936 give index 03, 03C5 and the intensity switch; the name Character Map Select is the heading 2931, not cited (true around: datasheet:IBM-PS2-Video-Subsystems-42G2193.raw.txt:2931)
vseq:register:0x03  101  over  191 is the render line only; "then stores the byte" is 192, not cited (true around: dosbox-x:src/hardware/vga_seq.cpp:192)
vseq:register:0x03  agrees dosbox-x 1  agrees-no  192 and 256 latch the byte; the font-table switch at 193-198 and its use by attribute bit 3 at vga_draw.cpp:2387 are not cited, nor case 189 or registration 275-276
vseq:register:0x04  1  over  3016 gives index 04 and 03C5; the name Memory Mode is the heading 3015, not cited (true around: datasheet:IBM-PS2-Video-Subsystems-42G2193.raw.txt:3015)
vseq:register:0x04  agrees dosbox-x 2  agrees-no  218 and 223-224 set the byte and the chained flag; the chain-4 address selection is vga_memory.cpp:404-410 and 2725, not cited
vseq:register:0x04  agrees dosbox-x 5  agrees-no  218 only stores; the 64-256KB effect is vga_memory.cpp:288 and no cited line ties EM to the character-map selection
vseq:register:0x04  agrees dosbox-x 1  agrees-no  259 is the read only; the write 218, the case label 258 and the registration 275-276 are not cited
```