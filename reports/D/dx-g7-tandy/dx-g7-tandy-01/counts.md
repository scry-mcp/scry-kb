# tandy: counts

Dictionary `tandy.json` in `../pkg/knowledge_rows/`.

## Entries

Written (7 of 7): `0xC0`, `0x1E0`, `0x1E4..0x1E7`, `0xC4`, `0xC5`, `0xC6`, `0xC7`.
Not written: none.

The listed key `0x01E4` is written as the range `0x1E4..0x1E7`, which holds it, so no
`merged.tsv` line is owed. `0x1E0` is written as the single port the install covers two of.

`0xC0`, `0xC4`, `0xC5`, `0xC6` and `0xC7` are `official`; `0x1E0` and `0x1E4..0x1E7` are
`source: emulator` (DOSBox-X's own aliases for a machine that is not Tandy).

## Rows

56 rows: 29 of `doc`, 27 of `dosbox-x` (0 of `mame`, which the dictionary does not declare).

Verdicts on the `doc` rows of dosbox-x: 9 `differs`, 6 `absent`, 6 `agrees` closures
(three in `0xC0`, two in `0xC6`, one in `0xC7`). Notes that are no verdict: 5 `extra`,
7 `place`. Every `doc` row whose subject is not `is` is closed by one class.

## Callees added

`dosbox-x:TandyDACModeChanged`, `dosbox-x:TandyDACDMAEnabled`,
`dosbox-x:TandyDACDMADisabled`, each `engine`.

## Documents

Found and added: *Tandy 1000 SL Technical Reference Manual* (Tandy, maker-guide), from the
TVDog archive at `ftp.oldskool.org`, a PDF with a 2004 Acrobat Capture text layer. Capture
`Tandy1000SL-Technical-Reference.raw.txt` (pdftotext -raw 26.10.0) and its PDF are in
`~/.local/state/scry/documents/`; its row is in `../pkg/knowledge_index/datasheets.json`.

No archive copy of that PDF exists: the Wayback Machine has no snapshot of the zip, of the
file or of its index at the time of writing. The row's `archive` URL is the archived TVDog
documents index page that lists the file, not a second copy of it.

The TI SN76494/SN76496 datasheet was already in the table and is cited for the 76496 data
format.

NEEDS-OCR: none.

## An audit finding taken

The read-only audit found four rows whose sentence or verdict lines did not hold. All four
were verified and fixed: `0xC0` rows 2 and 4 now cite the stores that do them
(`sn76496.cpp:319-324`, `338`, `348-353`), `0xC4` row D9 now says the read clears bits 3 and
7 (`mode&0x77`), and `0xC4` row D6 now cites the whole handler instead of the C4 case only.
