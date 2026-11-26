SLICE mame-sup1-05 (lane mame-sup1, dictionaries mc68681 and mc68681-commands, emulator mame)

Rows read: 74 (59 `doc` rows, 15 `mame` notes). Closures read: 15.

Verdicts: ok 77, over 11, agrees-no 1.

Not ok:

- mc68681:register:0x0E:read row 1 — over: line 1180 is only the table row; "Table 4-1" and which half is the read and which the write column come from MC68681.raw.txt 1164-1165 (true around: MC68681.raw.txt 1164-1165)
- mc68681:register:0x0E:read row 2 — over: 1184 gives the footnote's words only, not which entries carry the **; the marks are at MC68681.raw.txt 1180-1181 (true around: MC68681.raw.txt 1180-1181)
- mc68681:register:0x0E:read row 3 — over: 1119-1121 state the load and the countdown; "in counter mode" is 1115 and the quote starts mid-sentence (true around: MC68681.raw.txt 1115)
- mc68681:register:0x0E:read row 5 — over: quote 1123-1124 stops at "the next"; "start counter command" is 1125 (true around: MC68681.raw.txt 1125)
- mc68681:register:0x0E:read row 6 — over: 1138-1141 state the timer's read behaviour; "in timer mode" is 1131 (true around: MC68681.raw.txt 1131)
- mc68681:register:0x0E:read note 101 — over: "re-arms the timer" is start_ct(count) at mc68681.cpp 744, outside the cited 737-741 (true around: mc68681.cpp 743-744)
- mc68681:register:0x0E:read agrees mame 5 — agrees-no: the cited case shows the preload taken at the command only; "not recognized until" needs the write path, where CTUR and CTLR only store (mc68681.cpp 999-1004)
- mc68681:register:0x0F:read row 1 — over: 1125-1126 give the stop and the ISR clear; "in counter mode" is 1115 and the quote starts mid-sentence (true around: MC68681.raw.txt 1115)
- mc68681:register:0x0F:read row 4 — over: 1149-1150 continue the sentence begun at 1148 with "Because in timer mode" (true around: MC68681.raw.txt 1148)
- mc68681:register:0x0F:write row 1 — over: line 1181 is only the table row; "Table 4-1" and the column roles come from MC68681.raw.txt 1164-1165 (true around: MC68681.raw.txt 1164-1165)
- mc68681:command:0x00..0x0F note 101 — over: "bit 2 of the previous command byte" needs CR = data at mc68681.cpp 1832, outside the cited 1810-1819 (true around: mc68681.cpp 1832)
- mc68681:command:0x00..0x0F note 103 — over: "bit 2 of the previous command byte" needs CR = data at mc68681.cpp 1832, outside 1810-1815 (true around: mc68681.cpp 1832)

The eleven `over`s are one-line quote widenings; every one of them is true at the line named. The single `agrees-no` is the only one that needs code beyond a wider quote.