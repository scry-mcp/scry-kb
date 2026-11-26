SLICE dx-g10-vga_s3-01 (dictionary vga_s3, 24 entries).

Rows read: 101 (doc rows and dosbox-x notes).
Closures read: 85 (agrees, unfollowed and the closed structure/layout/parent/unseen closures).

Verdicts: ok 172, vs 7, over 3, wrong 2, agrees-no 2.

Every line that is not `ok`:

```
0x3D5  closed dosbox-x:src/hardware/vga_crtc.cpp 404  wrong      404 stores vga.config.line_compare, a store of chip state owed as a store or a row, not structure; row 4's agrees cites only 403
0x3D5  closed dosbox-x:src/hardware/vga_crtc.cpp 160  wrong      160 stores vga.config.line_compare, a program-visible write; the why names an outside holder, so a parent closure, and unseen is for a debugger's listing
0x3C0  row 101  over   694 only shows the null S3 hook; 'the standard VGA attribute controller handles the port' is not in it (true around: src/hardware/vga_attr.cpp:192-215, write_p3c0)
0x3C1  row 101  over   695 only shows the null S3 read hook; that the standard controller returns the indexed register is not in it (true around: src/hardware/vga_attr.cpp:418-426, read_p3c1)
0x30   agrees dosbox-x 3  vs   row 3 is an is row and owes no verdict; 504-505 also show only the E1 return, not the CR2D-CR2F half
0x31   row 101  vs     the display-start half is documented: row 4 quotes 3623-3626 'Bits 5-4 STRT-ADR 17,16'; extra is for what no official line speaks of
0x2D   row 101  vs     a differs that shows no difference: 442-453 return 0x88 for the Trio, whose PCI ID low byte the same file returns as 0x11 at 482, so 0x88 is the upper byte line 6969 asks for
0x2E   row 101  vs     a differs that shows no difference: 479-483 return 0x10 for Trio32 and 0x11 for Trio64, exactly row 2's values
0x2F   row 101  vs     a differs that shows no difference: 496-501 return 0x00 for the Trio and the quoted lines state no revision it departs from; 0x40 is the Trio64V+
0x39   row 101  over   92-94 and 523-524 show the store and the read; 'no check here gates the system control registers on it' needs the whole handler, where reg_lock2 is used only at 93 and 524 (true around: src/hardware/vga_s3.cpp:42-595)
0x4A   row 102  vs     a differs that shows no difference: 547-548 return the byte at the pointer without advancing, and the document increments on writes only (4071), so nothing departs from row 3
0x4A   agrees dosbox-x 2  agrees-no  148 stores at fstackpos; the row's 'and increments it' is 149 fstackpos++, not cited
0x4B   row 102  vs     a differs that shows no difference: 549-550 return the byte at the pointer without advancing, and the document increments on writes only (4083), so nothing departs from row 3
0x4B   agrees dosbox-x 2  agrees-no  153 stores at bstackpos; the row's 'and increments it' is 154 bstackpos++, not cited
```

Files written: `reader/reader.tsv` (186 verdict lines plus header) and `reader/times.tsv`. No other file touched, no commit.