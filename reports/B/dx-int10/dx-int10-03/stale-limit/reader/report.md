SLICE dx-int10-03 (dictionary int10; entries read: 26 present, 3 listed keys absent)

Rows read: 283 distinct rows (387 row-level verdict lines, since a doc row with an emulator verdict is judged twice).
Closures read: 285.
Verdict counts (672 lines): ok 639, over 15, wrong 11, vs 3, agrees-no 4, unfollowed-no 0, party 0, unreadable 0.

Every line that is not `ok`:

```
ibm-pc:call:0x10/0x12  1  over  "BL picks the function" is not in 464-466; the switch on BL is (true around: dosbox-x:src/ints/int10.cpp:508)
ibm-pc:call:0x10/0x12  5  over  "AL from 0 to 7..." reads video_mode; its copy from reg_al is (true around: dosbox-x:src/ints/int10.cpp:481)
ibm-pc:call:0x10/0x12  7  over  "the mode read from the BIOS data" is not in 70-72; the comment says it (true around: dosbox-x:src/ints/int10.cpp:65-69)
ibm-pc:call:0x10/0x12  parent 509-556  wrong  owner ibm-pc:call:0x10/0x12/BL=0x10 is not an entry of this dictionary (only BL=0x30 is written)
ibm-pc:call:0x10/0x12  parent 557-558  wrong  owner ibm-pc:call:0x10/0x12/BL=0x20 is not an entry of this dictionary
ibm-pc:call:0x10/0x12  parent 596-609  wrong  owner ibm-pc:call:0x10/0x12/BL=0x31 is not an entry of this dictionary
ibm-pc:call:0x10/0x12  parent 610-616  wrong  owner ibm-pc:call:0x10/0x12/BL=0x32 is not an entry of this dictionary
ibm-pc:call:0x10/0x12  parent 617-630  wrong  owner ibm-pc:call:0x10/0x12/BL=0x33 is not an entry of this dictionary
ibm-pc:call:0x10/0x12  parent 631-644  wrong  owner ibm-pc:call:0x10/0x12/BL=0x34 is not an entry of this dictionary
ibm-pc:call:0x10/0x12  parent 645-649  wrong  owner ibm-pc:call:0x10/0x12/BL=0x35 is not an entry of this dictionary
ibm-pc:call:0x10/0x12  parent 650-667  wrong  owner ibm-pc:call:0x10/0x12/BL=0x36 is not an entry of this dictionary
ibm-pc:call:0x10/0x12/BL=0x30  place P  over  "whose switch on BL has the case 0x30" is not in 508; the case is (true around: dosbox-x:src/ints/int10.cpp:559)
ibm-pc:call:0x10/0x12/BL=0x30  8  over  "Without an SVGA card an AL above 2 takes the default branch" is (true around: dosbox-x:src/ints/int10.cpp:563-571)
ibm-pc:call:0x10/0x12/BL=0x30  agrees dosbox-x 5  agrees-no  591-592 store the two BIOS bytes only; "next mode set" is the comment at dosbox-x:src/ints/int10.cpp:583
ibm-pc:call:0x10/0x13  place P  over  "hands it to the read or the write routine" is at (true around: dosbox-x:src/ints/int10.cpp:704-707)
ibm-pc:call:0x10/0x1A  place P  over  "hands the display codes to one routine for both directions" is at (true around: dosbox-x:src/ints/int10.cpp:752)
ibm-pc:call:0x10/0x1A  13  over  751 shows the condition only; the guarded call is (true around: dosbox-x:src/ints/int10.cpp:751-754)
ibm-pc:call:0x10/0x1C/0x00  place P  over  771 switches on AL but the value 0x00 is the case at (true around: dosbox-x:src/ints/int10.cpp:772)
ibm-pc:call:0x10/0x1B  18  over  "the counts are written" after the zeroing is at (true around: dosbox-x:src/ints/int10_misc.cpp:162-164)
ibm-pc:call:0x10/0x1B  17C  over  "leaves the count at 0" rests on the initialiser (true around: dosbox-x:src/ints/int10_misc.cpp:142)
ibm-pc:call:0x10/0x1B  agrees dosbox-x 3  agrees-no  761 sets AL only; the buffer fill is the call at dosbox-x:src/ints/int10.cpp:760
ibm-pc:call:0x10/0x4F/0x00  layout 5045  vs  5045 is an "Index:" line; layout closes the format/offset lines, this one is a key or see-also
ibm-pc:call:0x10/0x4F/0x01  12  vs  the subject, bit 11 of the mode, is the official line 5125 of row 6, not row 2
ibm-pc:call:0x10/0x4F/0x02  9  over  5240 stops mid-sentence ("in the list of"); the rest is (true around: rbil61:INTERRUP.A 5241)
ibm-pc:call:0x10/0x4F/0x06  agrees dosbox-x 4  agrees-no  873 cites reg_al; the register of the row, AH, is set by the call at dosbox-x:src/ints/int10.cpp:874
ibm-pc:call:0x10/0x4F/0x07  2  over  5450-5453 stop at the set subfunctions; "BL=01h gets it" is (true around: rbil61:INTERRUP.A 5454)
ibm-pc:call:0x10/0x4F/0x08  9  over  the set case stores AH=0 at (true around: dosbox-x:src/ints/int10.cpp:908); the cites stop at 907
ibm-pc:call:0x10/0x4F/0x08  7  over  the mode types listed are the guards at (true around: dosbox-x:src/ints/int10.cpp:897 and 918), not cited
ibm-pc:call:0x10/0x4F/0x08  10  vs  the sentence is about the set case's side effects, not about AH
ibm-pc:call:0x10/0x4F/0x08  agrees dosbox-x 2  agrees-no  only the 00h half is cited (896-907, 912-915); the 01h get case is at dosbox-x:src/ints/int10.cpp:917-927
ibm-pc:call:0x10/0x12/0x00  -  wrong  no entry with this key; the AL=00h case is written as ibm-pc:call:0x10/0x12/BL=0x30, rows 2 and its agrees verdicts
ibm-pc:call:0x10/0x12/0x01  -  wrong  no entry with this key; the AL=01h case is written as ibm-pc:call:0x10/0x12/BL=0x30, row 2
ibm-pc:call:0x10/0x12/0x02  -  wrong  no entry with this key; the AL=02h case is written as ibm-pc:call:0x10/0x12/BL=0x30, row 2
```

Note on the seed: the pilot's `0x10/0x12` and `0x10/0x12/BL=0x30` are already in the dictionary in rows shape, and the review's three AL-keyed ids (`/0x00`, `/0x01`, `/0x02`) were re-keyed into `BL=0x30`; I judged that entry's rows in place of the three absent keys. Files written: `reader.tsv` and `times.tsv`, nothing else.