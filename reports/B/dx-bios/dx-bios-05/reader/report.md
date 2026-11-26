SLICE dx-bios-05 (dictionary int1a, entries `ibm-pc:call:0x1A/0xB1/0x0C` and `ibm-pc:call:0x1A/0xB1/0x0D`)

- Rows read: 20 (10 per entry)
- Closures read: 0 (both entries carry only a `see-also` closure each, which no verdict class judges)
- Verdicts: `ok` 16, `over` 4

Lines that are not `ok`:

- `0x1A/0xB1/0x0C` row 3 (`out AH`, doc) `over`: 8859 gives the status (00h,87h) and a table reference only; "of which 00h is successful" is not in the line (true around: rbil61:INTERRUP.E 24-30)
- `0x1A/0xB1/0x0C` row 10 (`out AH`, dosbox-x) `over`: 3284-3289 show `CALLBACK_SCF(false)` and `reg_ah=0x00` only; "the 87h the document gives for a bad register" is the table's text, not the cited lines (true around: rbil61:INTERRUP.E 24-30)
- `0x1A/0xB1/0x0D` row 3 (`out AH`, doc) `over`: 8876 gives the status (00h,87h) and a table reference only; "of which 00h is successful" is not in the line (true around: rbil61:INTERRUP.E 24-30)
- `0x1A/0xB1/0x0D` row 10 (`out AH`, dosbox-x) `over`: 3290-3295 show `CALLBACK_SCF(false)` and `reg_ah=0x00` only; "the 87h the document gives for a bad register" is the table's text, not the cited lines (true around: rbil61:INTERRUP.E 24-30)

Written in my folder: `reader.tsv` (20 rows) and `times.tsv`. One thing to note: my first `date` write landed on the slice's own `times.tsv` by cwd accident; I restored it to its two original lines (`1795469068`, `1795469678`, 22 bytes) and kept my own times in `reader/times.tsv`.