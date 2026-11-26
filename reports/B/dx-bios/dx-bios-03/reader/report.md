**SLICE** dx-bios-03 (lane dx-bios; dictionaries int15, int16; 28 entries)

rows read: 349
closures read: 177

verdicts: ok 507, over 16, agrees-no 3, wrong 0, vs 0, party 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

```
ibm-pc:call:0x16/0x03  row 2   over  says "05h sets the rate and delay" but quotes 335-340,344; the line that holds it is 341 (true around: rbil61:INTERRUP.D:335-344)
ibm-pc:call:0x16/0x03  row 3   over  "With AL=05h" is not in quote 342; 341 states it (true around: rbil61:INTERRUP.D:341-343)
ibm-pc:call:0x16/0x03  row 4   over  "With AL=05h" is not in quote 343 (true around: rbil61:INTERRUP.D:341-343)
ibm-pc:call:0x16/0x03  row 5   over  "With AL=06h" is not in quote 345; 344 states it (true around: rbil61:INTERRUP.D:344-345)
ibm-pc:call:0x16/0x03  row 6   over  "With AL=06h" is not in quote 346; 344 states it (true around: rbil61:INTERRUP.D:344-346)
ibm-pc:call:0x16/0x03  row 11  over  quotes only the else 1431-1433; that AL=06h lands there is in 1425-1430 (true around: dosbox-x:src/ints/bios.cpp:1425-1433)
ibm-pc:call:0x16/0x03  row 12  over  same as row 11 (true around: dosbox-x:src/ints/bios.cpp:1425-1433)
ibm-pc:call:0x16/0x13  row 2   over  "01h returns the current shift status" is not in quote 581-584; it is at 585-586 (true around: rbil61:INTERRUP.D:581-586)
ibm-pc:call:0x16/0x13  agrees dosbox-x 2  agrees-no  lines branch on AL but never store a shift status from DX: 1454/1456 call SDL_SetIMValues on host state, 1459/1462 leave DL 0x81/0x00; the entry's own differs note (row 6) says as much
ibm-pc:call:0x16/0x14  row 3   over  "With AL=02h" is not in quote 606; 605 states it (true around: rbil61:INTERRUP.D:605-606)
ibm-pc:call:0x16/0x50/0x00  -- (no finding)
ibm-pc:call:0x15/0x53/0x0A  row 19  over  "always ... never 0x00, 0x02 or 0xFF" rests on the single store 7361; the whole case shows it (true around: dosbox-x:src/ints/bios.cpp:7349-7368)
ibm-pc:call:0x15/0x53/0x0A  row 20  over  same, store 7362 (true around: dosbox-x:src/ints/bios.cpp:7349-7368)
ibm-pc:call:0x15/0x53/0x0A  row 21  over  same, store 7363 (true around: dosbox-x:src/ints/bios.cpp:7349-7368)
ibm-pc:call:0x15/0x53/0x0A  row 22  over  same, store 7364 (true around: dosbox-x:src/ints/bios.cpp:7349-7368)
ibm-pc:call:0x15/0x53/0x0A  row 23  over  "always" rests on the single store 7365 (true around: dosbox-x:src/ints/bios.cpp:7349-7368)
ibm-pc:call:0x15/0x53/0x0A  row 24  over  "whatever BX holds" rests on the single store 7366 (true around: dosbox-x:src/ints/bios.cpp:7349-7368)
ibm-pc:call:0x15/0x53/0x13  agrees dosbox-x 3  agrees-no  quotes only the AL=00 disable branch 7514-7516; the enable and status branches are at 7519-7527
ibm-pc:call:0x15/0xE8/0x20  agrees dosbox-x 13  agrees-no  only the 7599 path stores 0x8600; the exhausted-list path 7592-7596 sets CF and then 7596 stores reg_eax=0x534D4150, so AH is 0x53, not 86h
ibm-pc:call:0x15/0x50  row 17  over  "only compares BP with 0 and never reads a code page" rests on 7618; the whole case 7615-7668 shows it (true around: dosbox-x:src/ints/bios.cpp:7615-7668)
```

One stray line above is a typo in this summary; the file itself has no verdict for `ibm-pc:call:0x16/0x50/0x00` beyond its ok rows. The complete authoritative list is `reader/reader.tsv`; `reader/times.tsv` holds the start and end epochs.