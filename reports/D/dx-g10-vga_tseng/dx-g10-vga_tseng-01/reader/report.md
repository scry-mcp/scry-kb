SLICE dx-g10-vga_tseng-01

Rows read: 117 (22 entries). Closures read: 41 (16 `agrees`, 6 `unfollowed`, 19 `structure`). Total judgements: 158.

Verdicts: ok 144, over 14.

Lines that are not `ok`:

1. `vga_tseng:register:0x31` row 1, over — quote 86-92 shows only the write handler; the read handler is at vga_tseng.cpp:214 (true around: dosbox-x:src/hardware/vga_tseng.cpp 214).
2. `vga_tseng:register:0x34` row 4, over — 5543 says "the ET4000's output tri-state pins"; "every output pin" comes from datasheet 5566-5571 (true around: datasheet:Tseng-ET4000-Graphics-Controller-1990.raw.txt 5566-5571).
3. `vga_tseng:register:0x06` row 5, over — 242 and 819 are write handlers only; "read back" is at 255 and 830 (true around: dosbox-x:src/hardware/vga_tseng.cpp 255,830).
4. `vga_tseng:register:0x07` row 5, over — "rather than EGA" is not in 6000-6001; it is stated at datasheet 6019-6021 (true around: datasheet:Tseng-ET4000-Graphics-Controller-1990.raw.txt 6019-6021).
5. `vga_tseng:register:0x07` row 6, over — 245 and 820 are writes only; reads at 256, 831 (true around: dosbox-x:src/hardware/vga_tseng.cpp 256,831).
6. `vga_tseng:register:0x07` row 7, over — same: writes at 245 and 820 only (true around: dosbox-x:src/hardware/vga_tseng.cpp 256,831).
7. `vga_tseng:register:0x07` row 8, over — same: writes at 245 and 820 only (true around: dosbox-x:src/hardware/vga_tseng.cpp 256,831).
8. `vga_tseng:register:0x3C6` row 4, over — 530-540 are the write handlers of 3C7-9; the read handlers that also clear are at 552-563 (true around: dosbox-x:src/hardware/vga_tseng.cpp 552-563).
9. `vga_tseng:register:0x3C9` row 2, over — 4484 gives the name and RW only; "next color value" is in no cited line.
10. `vga_tseng:register:0x3C9` row 3, over — 4484 gives the name and RW only; "next color value" is in no cited line.
11. `vga_tseng:register:0x3F` row 1, over — quote 186-192 is the write case only; the read handler is at vga_tseng.cpp:221 (true around: dosbox-x:src/hardware/vga_tseng.cpp 221).
12. `vga_tseng:register:0x23` row 1, over — quote 729-737 is the write case only; the read handler is at vga_tseng.cpp:804 (true around: dosbox-x:src/hardware/vga_tseng.cpp 804).
13. `vga_tseng:register:0x24` row 1, over — quote 745-754 is a comment only; the case is at 757 and the read at 805 (true around: dosbox-x:src/hardware/vga_tseng.cpp 757,805).
14. `vga_tseng:register:0x25` row 1, over — quote 760-769 is the write case only; the read handler is at vga_tseng.cpp:806 (true around: dosbox-x:src/hardware/vga_tseng.cpp 806).