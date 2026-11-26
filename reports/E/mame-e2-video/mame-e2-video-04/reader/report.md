SLICE: mame-e2-video-04, dictionary v9938 (mame).
Rows read: 200. Closures read: 45. Entries: 49.
Verdicts: ok 193, over 45, agrees-no 5, vs 1, wrong 1.
Every quote of the slice (378 ranges) was checked against its source at the pin and matches its digest; 0 faults.

Not ok:

v9938:register:0x00:write 101 over — "keeps bit 6" and "no line of the write path reads it" are not in 851-857 (true around: v9938.cpp:826-838; 1876 reads bits 1-3 only)
v9938:register:0x00:write 102 over — "keeps bit 5" and "no line of the write path reads it" are not in 851-857 (true around: v9938.cpp:826-838; 793-794 read bit 4 only)
v9938:register:0x01:write 7 over — layout 712-714 names BL IE0 M1 M2 SI MAG but not what they mean (true around: V9938.raw.txt:770-797)
v9938:register:0x01:write 105 over — the name F for the status bit is not in 793-794 (true around: V9938.raw.txt:1330; v9938.cpp:186-190)
v9938:register:0x08:write 9 over — layout 718-720 names MS LP TP CB VR 0 SPD BW but not their meanings (true around: V9938.raw.txt:804-846)
v9938:register:0x09:write 8 over — layout 724-726 names LN S1 S0 IL EO NT DC but not their meanings (true around: V9938.raw.txt:853-891)
v9938:register:0x04:write 1 over — "the pattern it also gives R#10" is not in 935-937 (true around: V9938.raw.txt:929-931)
v9938:register:0x06:write 2 over — "the title it also gives R#11" is not in 953-955 (true around: V9938.raw.txt:947-949)
v9938:register:0x0C:write 5 over — layout 991-993 does not carry the TEXT 2 blinking alternation (true around: V9938.raw.txt:998-999)
v9938:register:0x0D:write 5 over — layout 1014-1016 names ON and OF but not that they are display times (true around: V9938.raw.txt:1027-1028)
v9938:register:0x0F:write 3 over — layout 1211-1213 does not say what a read returns (true around: V9938.raw.txt:1218-1219; v9938.cpp:442-461)
v9938:register:0x0F:write 1501 over — "a value it does not already hold" and the palette pair are not in 867-869 (true around: v9938.cpp:834-838, 513-535)
v9938:register:0x11:write 4 over — layout 1253-1255 does not say the pointer serves an indirect write or that AII is auto increment (true around: V9938.raw.txt:1260-1266)
v9938:register:0x13:write 3 over — layout 1157-1159 does not say the value is a scanning line that raises the interrupt (true around: V9938.raw.txt:1164-1166)
v9938:register:0x15:write 1 over — "preset value" is not in 1045-1047 (true around: V9938.raw.txt:1058-1060)
v9938:register:0x16:write 1 over — "preset value" is not in 1051-1053 (true around: V9938.raw.txt:1058-1060)
v9938:register:0x17:write 3 over — layout 1116-1118 does not say the value is the first line the display shows (true around: V9938.raw.txt:1123)
v9938:register:0x20:write 2 over — "of a command" is not in 1280 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x21:write 2 over — "of a command" is not in 1282 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x22:write 2 over — "of a command" is not in 1284 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x23:write 2 over — "of a command" is not in 1286 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x24:write 2 over — "of a command" is not in 1289 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x25:write 2 over — "of a command" is not in 1291 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x26:write 2 over — "of a command" is not in 1293 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x27:write 2 over — "of a command" is not in 1295 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x28:write 2 over — "of a command" is not in 1298 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x29:write 2 over — "of a command" is not in 1300 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x2A:write 2 over — "of a command" is not in 1302 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x2B:write 2 over — "of a command" is not in 1304 (true around: V9938.raw.txt:1273-1275)
v9938:register:0x2E:write 4601 over — 2964-2969 show the return and the decode, but naming m_mode 5 to 8 GRAPHIC 4 to 7 is not in them (true around: v9938.cpp:77-81)
v9938:register:0x00:read 6 over — "resets the F flag" is not in layout 1328 (true around: V9938.raw.txt:1330-1331)
v9938:register:0x00:read agrees mame 6 agrees-no — 455-458 also clear bits 6 and 5 (m_stat_reg[0] &= 0x1f), which row 6 does not say
v9938:register:0x01:read 3 over — "bit 7" is not in 1352-1354 (true around: V9938.raw.txt:1345)
v9938:register:0x01:read 5 over — "bit 6" is not in 1360-1362 (true around: V9938.raw.txt:1345)
v9938:register:0x02:read 1207 wrong — 2847 clears bit 0, not bit 7; bit 7 is cleared only at 2905 and 2915, on a value transfer
v9938:register:0x03:read 3 over — "the collision, light pen or mouse reports" is not in 1407-1408 (true around: V9938.raw.txt:1417-1419)
v9938:register:0x03:read 1303 over — "holds only its reset value" is not in the TODO line 706 (true around: v9938.cpp:687)
v9938:register:0x04:read 1401 over — "reads the 0 of the reset value" is not in 706 (true around: v9938.cpp:707)
v9938:register:0x04:read agrees mame 3 agrees-no — 502-504 return the register but never show its value; the seven 1 bits and the 0 come from v9938.cpp:707
v9938:register:0x05:read 2 over — "the collision, the light pen or the mouse" and "the high bits of S#6" are not in 1411 (true around: V9938.raw.txt:1413, 1417-1419)
v9938:register:0x05:read 3 over — "the collision, light pen or mouse reports" is not in 1411 (true around: V9938.raw.txt:1417-1419)
v9938:register:0x05:read 1503 over — "holds only its reset value" is not in the TODO line 706 (true around: v9938.cpp:687)
v9938:register:0x06:read 2 over — "the ninth bit of the row S#5 reports" and "the field flag" are not in 1413 (true around: V9938.raw.txt:1397-1399, 1411)
v9938:register:0x06:read 1601 over — "reads the 0 of the reset value" is not in 706 (true around: v9938.cpp:708)
v9938:register:0x06:read agrees mame 3 agrees-no — 502-504 return the register but never show its value; the six 1 bits and the 0 come from v9938.cpp:708
v9938:register:0x07:read 3 over — "the last POINT or VRAM to CPU command" is not in 1424 (true around: V9938.raw.txt:1428-1429)
v9938:register:0x07:read 1701 over — "runs the pending command" is inside vdp_to_cpu and is not in 498-501 (true around: v9938.cpp:2913-2917)
v9938:register:0x07:read 1702 vs — rows 2 and lines 1428-1429 already say which commands write S#7; more places make this a differs on row 2, not an extra
v9938:register:0x08:read 3 over — "where the search command found the border color" is not in 1434-1435 (true around: V9938.raw.txt:1440-1441)
v9938:register:0x08:read agrees mame 3 agrees-no — 502-504 return the register but never show it holds the search's X; the store is v9938.cpp:2424
v9938:register:0x09:read 2 over — "the border X coordinate S#8 reports" is not in 1436-1437 (true around: V9938.raw.txt:1440-1441)
v9938:register:0x09:read agrees mame 3 agrees-no — 502-504 return the register but never show BX8; the store with |0xFE is v9938.cpp:2425