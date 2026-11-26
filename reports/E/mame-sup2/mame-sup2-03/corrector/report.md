SLICE: mame-sup2-03

FIXED: 25 of the 26 non-`ok` lines of `reader.tsv`.
- `z80sio-commands`, 10 `over` lines, all fixed. The table header lies in another entry's region, and a row can quote only its own region, so the bit pattern could not get its header quoted. Rows 0x08, 0x10, 0x18, 0x20, 0x30 and 0x38 now say "listed on the row 1 0 0 1" and so on, with no column names. 0x80 row 1 and 0xC0 rows 1 and 2 say "listed with the pair 1 0" / "1 1". 0x40 row 2 gained the quote of the D6/D7 mapping (10682-10683), which is in its own region. 0x30 row 2 gained its table-row quote (10656).
- `z80scc-device`, 1 fixed: row 17 lost the clause about scrambled digits, which the quoted lines do not show.
- `z80scc`, 14 lines fixed:
  - Quote widened: WR1 row 3 (bit 7 named at 6494-6495), WR3 row 29 and WR4 row 25 (the reset function header, 1123-1125), WR4 row 24 (1319), WR5 row 24 (1982), WR9 rows 25-27 (502 and 506).
  - WR5 row 11 now says the mode the capture prints as 'X21', instead of reading it as X1.
  - The five `agrees-no` lines are fixed by two new `extra` notes: WR1 note 27 (`m_wr1 &= 0x24` clears every other bit) and WR5 note 25 (`m_wr5 = 0x00` also clears D6, D5, D2 and D0).

KEPT: 1.
- `z80scc-device` row 21 (`differs` against row 17). The reader's suggestion of `extra` does not work: row 17 speaks of the register reset values, so `extra` is refused. The device also needs a `doc` row on reset (the check says "a device needs a row on reset"), and a non-`is` row owes a verdict. Row 21 still records what MAME's code sets (507-516). The values in the document are in Table 2-7, which the capture prints with letters for digits (1619-1640), so no value can be compared.

CHECK (`rows check --partial`, exit codes read):
- `z80sio-commands`: 0
- `z80scc-device`: 0
- `z80scc`: 0

ALSO CHANGED: no row that no reader refuted. I re-read every `agrees`, `unfollowed` and `absent` closure of the slice for the same slips. I also scanned every MAME note for function names missing from its quoted lines, and found none left. The WR10 `m_wr10 &= 0x60` keeps D6-D5 and clears only what the rows say is reset, so I left it.

Files: `corrections.tsv` and the three `check-<dictionary>.txt` are in the corrector folder. `review-z80sio-commands.txt`, `review-z80scc-device.txt` and `review-z80scc.txt` are regenerated in the slice folder.

QUESTIONS: Should a table header shared by several entries be quotable by each of them? Today the check rejects any quote outside the row's own entry region, and it also rejects a line that sits in two regions. So the writer could not give the `CMD2 CMD1 CMD0 = 0 0 1` form its header, and the 10 sio command rows lost their column names. I did not edit the tool.