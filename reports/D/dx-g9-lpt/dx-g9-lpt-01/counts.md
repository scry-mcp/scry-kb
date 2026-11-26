# dx-g9-lpt-01, the lpt dictionary

## Entries

Written: 9. Not written: 0.

| key | name | doc rows | notes |
|---|---|---|---|
| 0x278 | Data port at 0278h | 4 | 3 |
| 0x279 | Status port at 0279h | 3 | 3 |
| 0x27A | Control port at 027Ah | 3 | 2 |
| 0x378 | Data port at 0378h | 4 | 3 |
| 0x379 | Status port at 0379h | 3 | 3 |
| 0x37A | Control port at 037Ah | 3 | 3 |
| 0x3BC | Data port at 03BCh | 6 | 4 |
| 0x3BD | Status port at 03BDh | 10 | 7 |
| 0x3BE | Control port at 03BEh | 9 | 6 |

No merged.tsv: every listed key is the exact key of its entry, so no key needed a ranged covering
entry. `slice_complete.py` answers `all entries written`.

## Rows by party

- `doc`: 45. Seventeen of them are `is` rows, advice or a name, and owe no verdict.
- `dosbox-x`: 34 notes, by class: `place` 15, `differs` 12, `extra` 6, `absent` 1.

## Verdicts by class

- 28 doc rows carry a verdict, each on one class: `agrees` 16, `differs` 11, `absent` 1.
- The 20 `agrees` closures sit on those 16 rows; three rows take two closures (0x3BD row 2 and
  row 4, 0x3BE row 8), and 0x279/0x379 row 3 takes two because the write path is two places.

## Callees

None added or changed. Every emulator region is a `lines` section, so the lister lists each line
as a `list` item and no call is owed a callee decision; the shared `callees.json` is untouched.

## Documents

- Found, already in the tool: Ralf Brown's Interrupt List, release 61, `PORTS.B`, the port file
  of the list. It is the official source of every `doc` row; the dictionary names no
  `documents` entry because the list is not in the datasheet table.
- Added to the document table: none.
- NEEDS-OCR: none.
- No maker datasheet was looked for: the entries are the PC's parallel port registers, and the
  list's port file is the document the kinds table gives a port (the same source the ports
  dictionary uses).

## The old dictionary

There was none: the fifth column of `entries.tsv` is empty and the lane's
`pkg/knowledge_rows` held only `callees.json` before this slice.

## Local model

`candidates.md` was used as a pointer only. Every emulator line was read in
`~/Code/dosbox-x-presence` at pin 2a43c733; the line numbers it gave (parport.cpp 244/245, 131,
166, 172, 45) were checked and are right. It named no official document.

## Check

`rows check --partial .../lpt.json` exit 0: 269 items, 0 open, 0 faults.
