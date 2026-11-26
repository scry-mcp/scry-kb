SLICE dx-g8-vother-01

Rows read: 128
Closures read: 8
Verdicts: ok 109, over 21, vs 3, agrees-no 3

Every line that is not `ok`:

```
vother	0x3B4	6	over	60-64 store 0x40 or 0x00 from bit 5 only; the OR into the data reads is at 363 (true around: src/hardware/vga_other.cpp:363)
vother	0x3B4	agrees dosbox-x 3	agrees-no	68 returns the stored index; that its three high bits are zero is the mask at 58, not cited (found: vga_other.cpp:58)
vother	0x3B5	agrees dosbox-x 1	agrees-no	75 is one case's store and 293 a read default; neither shows the switch on the index (72) (found: vga_other.cpp:71-76)
vother	0x3B2	2	over	1413 registers the handler only; the shared index is the single store at 58 (true around: vga_other.cpp:58,1409-1416)
vother	0x3B6	2	over	1413 registers the handler only; sharing needs the loop at 1409-1416 (true around: vga_other.cpp:1409-1416)
vother	0x3B1	2	over	1414 registers the handler only; the index-selected write is the switch at 72 (true around: vga_other.cpp:71-72,1409-1416)
vother	0x3B1	3	over	1416 and 243-244 show registration and switch; the returns are 246-280 (true around: vga_other.cpp:243-280)
vother	0x3B3	2	over	1414 registers the handler only; the index-selected write is the switch at 72 (true around: vga_other.cpp:71-72,1409-1416)
vother	0x3B3	3	over	1416 and 243-244 show registration and switch; the returns are 246-280 (true around: vga_other.cpp:243-280)
vother	0x3B7	2	over	1414 registers the handler only; the index-selected write is the switch at 72 (true around: vga_other.cpp:71-72,1409-1416)
vother	0x3B7	3	over	1416 and 243-244 show registration and switch; the returns are 246-280 (true around: vga_other.cpp:243-280)
vother	0x3B8	1	over	1185-1188 and 1428 show dispatch and registration; the stores of mode_control are 1193,1202,1224-1225 (true around: vga_other.cpp:1193,1202,1224-1225)
vother	0x3BA	1	over	1244-1250 name the register and 1427 registers the handler; the returned byte is 1296 (true around: vga_other.cpp:1296)
vother	0x3BF	1	over	1228-1230 store the enable byte; the gating is the enable_bits tests at 1201 and 1215 (true around: vga_other.cpp:1201,1215)
vother	0x3DB	1	over	1346 names IS_TANDY_ARCH, which is Tandy and PCjr (true around: include/dosbox.h:237); 382-383 clear the trigger
vother	0x3DC	1	over	379-385 stop at the case label; the body is 386-396 (true around: vga_other.cpp:385-396)
vother	0x3DC	4	over	397-399 hold the break and two braces; the whole path is 385-399 (true around: vga_other.cpp:385-399)
vother	0x3D8	6	vs	its subject is bits 1,2,4 choosing the modes, which official rows 2 and 3 (2217-2221,2231-2232) speak of, so it is not extra; the text branch is 745-746, not quoted
vother	0x3D8	7	over	722-724 show the MCGA skip only; the store of the byte is at 720 (true around: vga_other.cpp:720)
vother	0x3D8	agrees dosbox-x 2	agrees-no	718-726 show only bit 1 (0x2); bit 0's resize is 752 and bit 2's use 731, neither cited (found: vga_other.cpp:731,752)
vother	0x3D9	3	over	2239-2240 say "Bit 5 color Select"; that it chooses the palette is not in the lines
vother	0x3D9	4	vs	its subject is bits 0-4's roles, which official rows 2 and 3 (2235-2239) speak of, so it is not extra
vother	0x3DE	1	over	765-767 and 1368-1376 register the port; the stores are 770 and 774 (true around: vga_other.cpp:769-774)
vother	0x3DE	2	over	774 stores val&0x03 in the else; that the else is Amstrad needs 1368-1372 (true around: vga_other.cpp:1368-1376)
vother	0x188	1	over	1244-1250... 685-690 name the register and 1378-1380 register the handler; the returned byte is 691 (true around: vga_other.cpp:691)
vother	0x3DA	1	vs	the Tandy capture names 03DA as the Write Video Array Address and Read Status register at Tandy1000SL-Technical-Reference.raw.txt:2242, so the note is not extra
vother	0x3DA	3	over	1398 registers the handler; the Tandy gate is at 1382 (true around: vga_other.cpp:1382-1401)
```

Files written: `reader/reader.tsv` and `reader/times.tsv` only. No edits elsewhere, no commit.