SLICE dx-int10-03

Rows read: 290 (my entries) · Closures read: 259 (plus 101 agrees/unfollowed closures) · Items: 653. Also read 0x10/0x12/BL=0x30 (9 rows, 4 verdicts, 12 closures) because my ids 0x12/0x00–0x02 no longer exist and their rows live there through 0x10/0x12's `parent` closure.

Verdicts: ok 637, over 2, vs 8, unfollowed-no 3, unreadable 3. With BL=0x30 added: ok 661, over 3, vs 8, unfollowed-no 3, unreadable 3.

Every line that is not `ok`:

```
0x10/0x12  row 7  over  "then the mode read from the BIOS data" is the callee INT10_SetCurMode, which the quoted lines only call (true around: dosbox-x:src/ints/int10_mode
s.cpp 831-832)
0x10/0x12/BL=0x30  row 8  over  the cited ranges never show that the default is what AL>2 takes without an SVGA card (true around: dosbox-x:src/ints/int10.cpp 571-589)
0x10/0x13  unfollowed dosbox-x 2  unfollowed-no  line 707 hands reg_al to INT10_WriteString, so an in AL row is established; the same line is agrees for rows 3-7 of this entry
0x10/0x18  row 11  over  "the code the font table is asked for" is not in the cited lines, which only hand reg_cl over (true around: dosbox-x:src/ints/int_dosv.cpp 1412-14
15)
0x10/0x1C/0x00  row 6  vs  the official bitfields (rbil61:INTERRUP.A 4129-4132) say bits 3-15 unused, so this is a differs on row 3, not an extra
0x10/0x1B  row 16  vs  doc row 11 asserts the video memory byte (rbil61:INTERRUP.A 3997-3998); a constant 03h departs from it, so the class is differs on row 11
0x10/0x1B  row 19  vs  doc row 5 asserts offset 00h holds the static table pointer (rbil61:INTERRUP.A 3965); the note restates that fact, so it is no extra
0x10/0x1B  row 20  vs  doc rows 2 and 3 assert BX=0000h fills the buffer and AL=1Bh (rbil61:INTERRUP.A 3953-3957); the note restates them
0x10/0x4F/0x00  row 13  vs  doc rows 3 and 4 assert AL=4Fh and AH status (rbil61:INTERRUP.A 5034-5038); the note restates them as the routine return
0x10/0x4F/0x01  row 12  vs  row 6's sentence names bits 15, 14 and 8-0 only; bit 11 is not in it, so the differs shows no difference (mode bits: rbil61:INTERRUP.
A 5119-5127)
0x10/0x4F/0x01  unfollowed dosbox-x 2  unfollowed-no  line 824 hands reg_cx and es:di, which is the whole row; the same hand-off is agrees in 0x4F/00 row 2 and 0
x4F/04 row 3
0x10/0x4F/0x03  row 5  vs  doc row 4 asserts BX is the video mode with bits 13-15 (rbil61:INTERRUP.A 5343-5346) and the emulator returns the last mode masked with 0x7fff (dosbox
-x:src/ints/int10_vesa.cpp 562-567): a differs on row 4
0x10/0x4F/0x06  unfollowed dosbox-x 3  unfollowed-no  line 874 hands reg_cx to the routine, the same hand-off closed agrees for 0x4F/04 row 3
0x10/0x4F/0x0A  row 10  vs  doc row 5 asserts ES:DI/CX for BL=00h (rbil61:INTERRUP.A 5538-5543) and row 5 is already agreed; the note restates it
0x10/0x12/0x00  entry  unreadable  no such entry in int10.json or review-int10.txt; its AL subfunction rows are inside 0x10/0x12's parent closure to 0x10/0x12/BL=0x30
0x10/0x12/0x01  entry  unreadable  same as above
0x10/0x12/0x02  entry  unreadable  same as above
```

Notes: the three `unreadable` lines are the slice list naming ids the dictionary no longer has: the writer merged AL=00h/01h/02h under BL=0x30 ("vertical resolution"), so those three were judged at 0x10/0x12/BL=0x30 and passed there except row 8. `reader.tsv` and `times.tsv` are in the slice's `reader/` folder; nothing else was written, no commit, no test.