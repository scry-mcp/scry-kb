SLICE dx-g7-gus-01

Rows read: 24 (9 entries: `0x10C..0x10F`, `0x00`–`0x07`)
Closures read: 11 (`agrees`)

Verdicts: 30 `ok`, 3 `over`, 1 `wrong`, 1 `agrees-no`

Not `ok`:

- `ibm-pc:register:0x10C..0x10F` row P — `over`: quote 1461-1470 only shows installation at `addr`; the UltraMax control register selecting that base is at 1898-1900 (true around: `dosbox-x:src/hardware/gus.cpp:1898-1900`).
- `ibm-pc:register:0x10C..0x10F` `agrees dosbox-x 3` (1440-1450) — `agrees-no`: the body also drops writes while the codec is disabled (1440-1441) and retunes the mixer channel on a sample-rate change (1443-1447), more than "read and written" and covered by no note.
- `ibm-pc:register:0x00` row 1 — `over`: line 1107 is only the heading "Voice Control Register - (0,80)"; "8-bit" and "of the selected voice" are not in it (true around: `datasheet:GUS-Lowlevel-Toolkit-222.raw.txt:1067-1071`).
- `ibm-pc:register:0x01` row 1 — `over`: line 1149 names only "Frequency Control Register - (1,81)"; "16-bit" and "of the voice" are not in it (true around: `datasheet:GUS-Lowlevel-Toolkit-222.raw.txt:1067-1073`).
- `ibm-pc:register:0x01` row 3 — `wrong`: line 1157 says "less than 0", not "below one", and "amount added to (or subtracted from)", not merely added.

Files written: `reader/reader.tsv`, `reader/times.tsv`.