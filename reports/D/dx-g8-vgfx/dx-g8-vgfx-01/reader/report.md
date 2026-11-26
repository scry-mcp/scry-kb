SLICE dx-g8-vgfx-01

Rows read: 89. Closures read: 46. Verdicts: 86 ok, 31 over, 17 agrees-no, 1 wrong.

Wrote `reader/reader.tsv` (135 lines) and `reader/times.tsv`. Every one of the 1453 quoted lines was compared against the real source at its line number (datasheet capture and the DOSBox-X checkout); all match, the only mismatch being the review printer's 110-character cut, never a wrong quote.

Every line that is not `ok`:

```
0x3CE 1  over       12440 alone lacks "of the graphics controller" (true around: PS2-...raw.txt:12423-12424)
0x3CE 4  over       12445 alone does not say which bits; the "-" marks over bits 7-4 are 12443-12444
0x3CE 5  over       "upper bits" is the figure 12443-12444; the OCR e is 12443/12445
0x3CF 2  over       12425 is the fragment "read/write."; "All registers are" is 12424
0x3CF 4  over       "indices" is the table header 12426-12427, not quoted
0x3CF 5  over       same header; 12434-12437 give only names and numbers
0x00 2   over       12459-12462 give the map labels; "bits 3-0" is 12467
0x00 3   over       bits 7-4 and the OCR e are the figure 12452-12458
0x00 E   over       "for write mode 0" is not in 48-50 (true around: vga_memory.cpp:174-180)
0x00 agrees 4  agrees-no  47-50 only build the config value; the map write in write mode 0 is vga_memory.cpp:174-180
0x01 2   over       12481-12484 give the map labels; "bits 3-0" is 12488
0x01 3   over       bits 7-4 and the OCR e are the figure 12474-12480
0x01 E   over       "for the write path" is not in 64-67 (true around: vga_memory.cpp:174-180)
0x01 agrees 4  agrees-no  63-69 precompute the enable mask; write mode 0's use is vga_memory.cpp:174-180
0x01 agrees 5  agrees-no  63-68 only combine the enable field; the map receiving the value is vga_memory.cpp:178
0x02 3   over       bits 7-4 are the figure 12496-12501; 12502 is only "Set to e..."
0x02 E   over       "displayed" is not in 79; no code displays vga.config
0x03 3   over       bits 7-5 and OCR a are the figure 12526-12528
0x03 E   over       "for the read-modify-write path" is not in 86 (true around: vga_memory.cpp:2727-2762)
0x03 agrees 4  agrees-no  82-87 capture FS as raster_op; the four operations are RasterOp 157-166, not cited
0x03 agrees 6  agrees-no  place 2 is case 0x03 (write mode 3, 189-193); rotation there is more than row 6 says, no extra note
0x03 agrees 7  agrees-no  176-179 show rotate before logic; "except the system latches" is not shown (latch written at vga_memory.cpp:323,384)
0x04 2   over       "bits 1-0" comes from 12559, not 12560-12562
0x04 3   over       bits 7-2 are the figure 12559-12560; 12561 is only "Set to 0..."
0x04 agrees 5  agrees-no  296-297 operate on the parameter "plane"; its origin as read_map_select is vga_memory.cpp:591-592
0x05 2   over       the bit numbers are the figure 12573-12574, not the legend 12576-12580
0x05 3   wrong       the row says bits 7-4 but line 12574 "- IC2561SR OE RM -I WM" puts the reserved bits at 7 and 2
0x05 12  over       12620 prints "a bits"; the sentence's 8 is not in the line
0x05 G   over       8133/8150 are only the test; the 2BPP drawer chosen is 8134/8151
0x05 agrees 4  agrees-no  107-113 store the mode and re-run DetermineMode; the 256-color choice is vga.cpp:313-317
0x05 agrees 5  agrees-no  107-117 only store the fields; the SR effect is the 2BPP drawer at vga_draw.cpp:8133-8135/8150-8152
0x05 agrees 8  agrees-no  324-326 return latch.b[plane]; plane as the Read Map Select is vga_memory.cpp:591-592
0x05 agrees 8b agrees-no  404-410 give the low 2 bits as plane index; the chain-4 dependence (vga.config.chained, vga_memory.cpp:2725) is not cited
0x05 agrees 9  agrees-no  112-113 only store WM; the function select logic in modes 0, 2, 3 is vga_memory.cpp:174-180,185-188,189-193
0x05 agrees 11 agrees-no  181-184 write the latches; "which a read loads" is vga_memory.cpp:323
0x06 2   over       12632-12634 are the legend lines; the bit numbers are the figure 12629-12630
0x06 3   over       bits 7-4 and the OCR e are the figure 12629-12631
0x06 A   over       "nothing reads GM bit 0" is a negation no cited line shows; "mode chosen from the attribute controller" is vga.cpp:313-314
0x06 agrees 5  agrees-no  309-317 replace A0 with a higher bit; the odd/even map chosen by A0 is vga_memory.cpp:296-297
0x07 3   over       bits 7-4 and OCR a are the figure 12662-12664
0x07 E   over       "display configuration" is not in 185; "for the read comparison" is vga_memory.cpp:329
0x08 2   over       12677 prints "7 6 5 4 3 2 1" without the 0; "bits 7- 0" is 12680
0x08 8   over       12689 is the fragment "simultaneously."; 12688 carries the sentence
0x08 agrees 3  agrees-no  176-179 show neither the mask's 1/0 meaning (RasterOp 157-160) nor the latch's role
0x08 agrees 4  agrees-no  176-179 are the body of case 0x00 but the case label (173-174) is not cited
0x08 agrees 8  agrees-no  all-maps simultaneity is the 32-bit mask over the expanded value (RasterOp 157-160), not cited
0x09 1   over       205-209/240-242 are the default for any index; the index-9 case is 210-215
0x09 3   over       "with no SVGA handler" is the guard at 206, not quoted
0x09 4   over       the cited default names no index; 9 reaches it only because 0-8 are the cases above (vga_gfx.cpp:221-248)
```

No edit was made anywhere outside `reader/` (a stray `times.tsv` I created in the DOSBox-X checkout by running the command from the wrong folder was removed, and its `git status` is clean).