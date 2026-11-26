**SLICE**: dx-int10-04 (dictionary `int10`, 22 entries of the INT 10h AX/J3/JEGA tail).

Rows read: 160 entry rows plus 42 closures (23 `agrees`, 19 `unfollowed`), 202 in all. Every entry in `entries.tsv` was found in `review-int10.txt`.

Verdicts: ok 151, over 26, wrong 2, agrees-no 8, unfollowed-no 15. No `vs`, `party` or `unreadable`.

Lines that are not `ok`:

```
ibm-pc:call:0x10/0x51/0x00  1   over  7514-7515 say REGISTER EXTERNAL CHARACTER and AX = 5100h, not pattern (true around: rbil61:INTERRUP.A 7519)
ibm-pc:call:0x10/0x51/0x00  3   over  7517 says BL = character height (10h) with no unit; "in bits" is in neither it nor the region
ibm-pc:call:0x10/0x51/0x00  P   over  case 0x51 is line 1011, absent from the quote 74, 1013, 1022 (true around: int10.cpp 1011)
ibm-pc:call:0x10/0x51/0x00  7   over  32 bytes is not in 1034-1038; the 16 iterations are at 1032 (true around: int10.cpp 1032)
ibm-pc:call:0x10/0x51/0x00  8   over  16 by 16 is at 1031 and 32 bytes needs 1032, neither quoted (true around: int10.cpp 1031-1032)
ibm-pc:call:0x10/0x51/0x00  agrees dosbox-x 2   agrees-no  place 1031-1042 tests w_chr but never cites 1028 where reg_bh is read
ibm-pc:call:0x10/0x51/0x00  agrees dosbox-x 3   agrees-no  place 1031-1042 tests h_chr but never cites 1029 where reg_bl is read
ibm-pc:call:0x10/0x51/0x01  1   over  7523-7524 say READ CHARACTER and AX = 5101h, not pattern or into a buffer (true around: rbil61:INTERRUP.A 7528)
ibm-pc:call:0x10/0x51/0x01  3   over  7526 says BL = character height with no unit; "in bits" is not in it or the region
ibm-pc:call:0x10/0x51/0x01  P   over  case 0x51 is line 1011, absent from the quote 74, 1013, 1054 (true around: int10.cpp 1011)
ibm-pc:call:0x10/0x51/0x01  7   over  the width 8 comes from 1063, outside the quote 1067-1078 (true around: int10.cpp 1063)
ibm-pc:call:0x10/0x51/0x01  agrees dosbox-x 2   agrees-no  place 1063-1074 tests w_chr but never cites 1060 where reg_bh is read
ibm-pc:call:0x10/0x51/0x01  agrees dosbox-x 3   agrees-no  place 1063-1074 tests h_chr but never cites 1061 where reg_bl is read
ibm-pc:call:0x10/0x51/0x01  agrees dosbox-x 5   agrees-no  1089-1091 write through buf_es/buf_bp but never cite 1057-1058 where they come from ES:BP
ibm-pc:call:0x10/0x52/0x00  P   over  case 0x52 is line 1104, absent from the quote 74, 1107, 1108 (true around: int10.cpp 1104)
ibm-pc:call:0x10/0x52/0x00  4   over  "a nonzero buffer" is the if/else at 1110-1111, outside the quote (true around: int10.cpp 1110-1111)
ibm-pc:call:0x10/0x52/0x00  unfollowed dosbox-x 3   unfollowed-no  SetVTRAMChar at 1118 is a video-RAM fill; 1112-1118 store no guest register, which row 3 needs
ibm-pc:call:0x10/0x52/0x01  1   over  7538-7539 say GET VIRTUAL TEXT RAM BUFFER, not the segment (true around: rbil61:INTERRUP.A 7540)
ibm-pc:call:0x10/0x52/0x01  P   over  case 0x52 is line 1104, absent from the quote 74, 1107, 1122 (true around: int10.cpp 1104)
ibm-pc:call:0x10/0x82  S   over  1134-1141 and 1156 do not name the AX CRT BIOS; its test is at 1154 (true around: int10.cpp 1154)
ibm-pc:call:0x10/0x82  2   over  "On a J3 machine" is the condition at 1135, outside the quote 1142-1152 (true around: int10.cpp 1135)
ibm-pc:call:0x10/0x82  3   over  1154 breaks on CRTBIOSMode()==0x01 (US mode); nothing cited ties it to "neither J3 nor Japanese" (true around: 1135, 1154)
ibm-pc:call:0x10/0x82/0x00  P   over  case 0x82 is line 1134, absent from the quote 74, 1156, 1157 (true around: int10.cpp 1134)
ibm-pc:call:0x10/0x82/0x00  agrees dosbox-x 3   agrees-no  1159 alone never cites 1158 where BL==FFh picks the current-mode read; the previous-mode half is only 1163's comment
ibm-pc:call:0x10/0x83  S   over  1173-1183 do not name the AX CRT BIOS; its test is at 1181 (true around: int10.cpp 1181)
ibm-pc:call:0x10/0x83  2   wrong  1174 if (J3_IsJapanese()) is the case's first test; 1181 is the second
ibm-pc:call:0x10/0x83/0x00  P   over  case 0x83 is line 1173, absent from the quote 74, 1183, 1184 (true around: int10.cpp 1173)
ibm-pc:call:0x10/0x85  S   over  the comment at 1199 says Get attr; kanji comes from GetKanjiAttr() at 1200, not quoted (true around: int10.cpp 1200)
ibm-pc:call:0x10/0x88  S   over  the quoted lines name the gaiji font table but answering its address is 1206-1207, not quoted (true around: int10.cpp 1206-1207)
ibm-pc:call:0x10/0xF0  unfollowed dosbox-x 2   unfollowed-no  235 IO_Write(port,bl) shows bl written to the port as the register number, so the row is established there
ibm-pc:call:0x10/0xF1  unfollowed dosbox-x 3   unfollowed-no  247 IO_Write(port,bl) shows bl written to the port as the value to write
ibm-pc:call:0x10/0xF1  unfollowed dosbox-x 4   unfollowed-no  251 and 254 write only bl; bh is written at 252 and 255, uncited
ibm-pc:call:0x10/0xF2  8   over  that DX 20h-38h leave regs at 0 is EGA_RIL's initialisation at 189-191, not in the quote (true around: int10_misc.cpp 189-191)
ibm-pc:call:0x10/0xF2  unfollowed dosbox-x 2   unfollowed-no  273 IO_Write(port,ch+i) shows ch as the starting register number written to the index port
ibm-pc:call:0x10/0xF2  agrees dosbox-x 5   agrees-no  274 writes to an uncited dst and never cites 1221 nor the cl loop at 271, so read alone it names neither ES:BX nor CL bytes
ibm-pc:call:0x10/0xF2  unfollowed dosbox-x 6   unfollowed-no  276 is a port read, not the path a return to the guest takes; the body 266-277 stores no guest register
ibm-pc:call:0x10/0xF3  8   over  that regs==0 is a single-register port is EGA_RIL's initialisation at 189-191, not in the quote (true around: int10_misc.cpp 189-191)
ibm-pc:call:0x10/0xF3  unfollowed dosbox-x 2   unfollowed-no  298 IO_Write(port,ch+i) shows ch as the starting register number written to the index port
ibm-pc:call:0x10/0xF3  unfollowed dosbox-x 3   unfollowed-no  298 never mentions cl; the count is the loop bound at 292 and 297, uncited
ibm-pc:call:0x10/0xF3  unfollowed dosbox-x 5   unfollowed-no  299 reads src but neither cites 1224 where ES:BX becomes src nor the cl loop at 292, 297
ibm-pc:call:0x10/0xF3  unfollowed dosbox-x 6   unfollowed-no  294 is a port write of a buffer byte, not the path a return to the guest takes; the body 283-303 stores no guest register
ibm-pc:call:0x10/0xF4  agrees dosbox-x 3   agrees-no  314-316 use tbl but never cite 1227 where ES:BX becomes tbl
ibm-pc:call:0x10/0xF5  unfollowed dosbox-x 2   unfollowed-no  329 mentions no cx; the count is the loop bound at 325, the records the body 327-341
ibm-pc:call:0x10/0xF5  unfollowed dosbox-x 3   unfollowed-no  326 never cites 1230 where ES:BX becomes tbl, so read alone it does not name ES:BX
ibm-pc:call:0x10/0xF5  unfollowed dosbox-x 4   unfollowed-no  338 is a port write, not the path a return to the guest takes; the body 324-342 stores no guest register
ibm-pc:call:0x10/0xFA  P   wrong  the sentence says no call to a helper of its own, but 1233 calls INT10_EGA_RIL_GetVersionPt()
ibm-pc:call:0x10/0xFA  3b  over  the case alone cannot show BX is never 0; GetVersionPt returns offset 0x30 at int10_misc.cpp 186 (true around: 183-187)
ibm-pc:call:0x10/0xFE  unfollowed dosbox-x 5   unfollowed-no  the whole case 1238-1243 has no else and stores ES:DI only inside the engine condition; 1239 is not where the answer goes through
ibm-pc:call:0x10/0xFF  P   over  "inside a DOS/V CJK video mode" is the condition at 1245 within the case, not a condition on reaching case 0xff at 1244
ibm-pc:call:0x10/0xFF  7   over  the characters' source is WriteCharTopView's body (seg = GetTextSeg(), int10_char.cpp 991), not the cited call (true around: 990-998)
ibm-pc:call:0x10/0xFF  unfollowed dosbox-x 4   unfollowed-no  WriteCharTopView at 1246 writes screen memory, not a register; the whole case 1244-1251 stores no guest register
```

Files written: `reader/reader.tsv` and `reader/times.tsv`. Nothing else touched.