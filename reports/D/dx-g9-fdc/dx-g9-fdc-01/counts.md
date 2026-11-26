# Slice dx-g9-fdc-01, dictionary fdc

## Entries

Written: 8 of 8.

- fdc:register:0x00 status register A
- fdc:register:0x01 status register B
- fdc:register:0x02 DOR
- fdc:register:0x04 main status register (read) and DSR (write)
- fdc:register:0x05 data register
- fdc:register:0x07 digital input register (read) and CCR (write)
- fdc:register:0xBE PC-98 mode register (source: emulator)
- fdc:register:0x4BE PC-98 3-mode register (source: emulator)

Not written: none.

## Rows

50 rows: 27 of the document, 23 of dosbox-x (11 differs, 8 extra, 4 place).
64 quotes. 24 `agrees` closures.

Verdicts by class, one per doc row that owes one (the `is` rows owe none; the 0x00 and
0x01 rows carry an `agrees` beside their `is` row):

- agrees: 10
- differs: 11
- absent: 0
- unfollowed: 0

## Callees

None added or changed. The emulator regions are declared as line spans, so no call was
listed and the callee table was not needed.

## Documents

Found and added to the lane's document table (`pkg/knowledge_index/datasheets.json`) and to
`~/.local/state/scry/documents/`:

- Intel 82077SL CHMOS single-chip floppy disk controller, order 290410-001, May 1991.
  bitsavers.org capture `82077SL.pdf`, OCR, text capture with `pdftotext -raw` 26.10.0.
  It documents the AT register map the entries cover: SRA and SRB in PS/2 and Model 30
  modes, DOR, MSR, DSR, FIFO, DIR in PC-AT, PS/2 and Model 30 modes, and CCR.

Missing:

- No register-level NEC PC-98 floppy interface document was found in any of the five
  searched places. The PC-9800 Series Technical Data Book HARDWARE 1993 (archive.org) gives
  port 00BEH as a mode-change write and a mode-status read but its OCR table is garbled and
  it names no 04BEH; the two PC-98 entries are therefore `source: emulator` with `searched`
  filled. The book is a candidate for `unreadable.txt` (not added by this slice).

## Merges

None. The entries are single keys, not a ranged key.
