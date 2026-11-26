SLICE mame-sup2-03: 258 rows and 75 closures read across 22 entries. `reader.tsv` and `times.tsv` are in the reader folder.

- **Entries:**
  - 10 in `z80sio-commands`: 0x08, 0x10, 0x18, 0x20, 0x28, 0x30, 0x38, 0x40, 0x80, 0xC0.
  - 1 in `z80scc-device`: `chip:device:z80scc`.
  - 11 in `z80scc`: WR0 to WR10.
- **Verdicts:** ok 307, over 19, agrees-no 5, vs 1, unreadable 1. There are no wrong, party or unfollowed-no.
- **Typed rows:** the four-class split is rows 258 = 41 + 21 + 196 by dictionary, closures 75 = 11 + 0 + 64.

Everything below is not `ok`. The 17 `over` verdicts marked "(true around: ...)" are true in the file the fix would widen the quote to.

**z80sio-commands**
- **0x08 row 2, over:** "CMD2 CMD1 CMD0 = 0 0 1" rests on line 10651 without the table header at `UM0081.raw.txt:10649` (true around: `UM0081.raw.txt:10649-10651`).
- **0x10 row 2, over:** same missing header (true around: `UM0081.raw.txt:10649-10652`).
- **0x18 row 2, over:** same missing header (true around: `UM0081.raw.txt:10649-10653`).
- **0x20 row 2, over:** same missing header (true around: `UM0081.raw.txt:10649-10654`).
- **0x30 row 2, over:** "= 1 1 0" is not in the only quoted line, 10671 (true around: `UM0081.raw.txt:10649-10656`).
- **0x38 row 4, over:** same missing header (true around: `UM0081.raw.txt:10649-10657`).
- **0x40 row 2, over:** the D6/D7 to Code 0/Code 1 mapping is at 10682 and "WR0" is not quoted (true around: `UM0081.raw.txt:10682-10703`).
- **0x80 row 1, over:** "WR0 D7 D6 = 10" rests on line 10704 without the Table 14 header or the D6/D7 mapping (true around: `UM0081.raw.txt:10682-10704`).
- **0xC0 row 1, over:** "CRC Reset Code 1, Code 0 pair 1 1" is not in line 10705 alone (true around: `UM0081.raw.txt:10697-10705`).
- **0xC0 row 2, over:** same gap as 0x80 row 1 (true around: `UM0081.raw.txt:10682-10705`).

**z80scc-device**
- **Row 17, over:** "the capture's table digits are scrambled and are not read here" is not shown by lines 1617-1618 (true around: `SCC-UserManual-1992.raw.txt:1619-1627`, Table 2-7 with letters in place of digits).
- **Row 21, vs:** the sentence is right (`z80scc.cpp:507-516`). But row 17 gives no values, only "shown in Table 2-7", so the `differs` note shows no difference. `place` or `extra` would fit.

**z80scc, register 0x01 (WR1)**
- **Row 3, over:** "When D7 is 0" is not in 6518-6522, which only say "When programmed to 0" and name bit 6 (true around: `SCC-UserManual-1992.raw.txt:6494-6522`).
- **Closure `agrees mame` on row 25, agrees-no:** line 1139 `m_wr1 &= 0x24` clears D0 but also D1, D3, D4, D6 and D7. No row or note says so.

**z80scc, register 0x03 (WR3)**
- **Row 29, over:** "MAME's channel reset, z80scc_channel::device_reset" is not in line 1140 alone (true around: `z80scc.cpp:1128-1140`).

**z80scc, register 0x04 (WR4)**
- **Row 24, over:** "get_clock_mode" is not in 1321-1331; the header is at 1319 (true around: `z80scc.cpp:1317-1331`).
- **Row 25, over:** same as WR3 row 29, for line 1141 (true around: `z80scc.cpp:1128-1141`).

**z80scc, register 0x05 (WR5)**
- **Row 11, unreadable:** line 6964 prints "X21 mode" next to page-number debris (6963 "5-10"), and the sentence says X1.
- **Row 24, over:** "the check runs when WR5 is written" is not in 1360-1366; the call is at line 1982 (true around: `z80scc.cpp:1982`).
- **Closure `agrees mame` on rows 4, 12, 15 and 21, agrees-no:** line 1142 `m_wr5 = 0x00` resets D7, D4, D3 and D1, but also D6, D5, D2 and D0. No row or note says so.

**z80scc, register 0x09 (WR9)**
- **Rows 25, 26 and 27, over:** "MAME's hardware reset" is not in 507-508 alone; the function header is at 502 (true around: `z80scc.cpp:502-508`).

The `over` calls on the "CMD2 CMD1 CMD0" header and on function names missing from the quoted lines apply the rule literally. They are cheap to fix by widening the quote.