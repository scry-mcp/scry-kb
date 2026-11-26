# ide: what this slice wrote

## Entries

Written: 13 of 13, all in `pkg/knowledge_rows/ide.json`.

- ide:register:0x1F0 (data)
- ide:register:0x1F1 (error and features)
- ide:register:0x1F2 (sector count)
- ide:register:0x1F3 (sector number and LBA low)
- ide:register:0x1F4 (cylinder low)
- ide:register:0x1F5 (cylinder high)
- ide:register:0x1F6 (drive and head)
- ide:register:0x1F7 (status and command)
- ide:register:0x3F6 (alternate status and device control)
- ide:register:0x3F7 (drive address)
- ide:register:0x430 (PC-98 IDE selection)
- ide:register:0x432 (PC-98 IDE device select)
- ide:register:0x435 (PC-98 present devices)

Not written: none.

Ten entries are `official` against ATA-1. The three PC-98 ports are entries with
`source: emulator` and their own `searched`, because no official document for those ports
was found (see DOCUMENTS).

## Rows by party

- `doc`: 73 rows, 77 of the 113 quotes.
- `dosbox-x`: 30 notes (28 `extra`, 2 `differs`), 36 quotes.
- `mame`: none; the dictionary has no MAME code.

## Verdicts by class

`rows check` counts a verdict as one class per doc row. Across the ten official entries:

- `agrees` closures: 16
- `unfollowed` closures: 3 (0x1F0 read, 0x1F0 write, 0x1F7 command write: the transfer
  and the command set are the device's engine, which the callee table does not follow)
- `differs` notes: 2 (0x3F7 read, where DOSBox-X returns a value where the register's bit 7
  is high impedance; and 0x1F7 read, where the pending interrupt is cleared only when the
  drive is not busy)
- `absent` notes: 0
- `extra` notes: 28

Doc rows are subjects `is` (54), `read` (10), `write` (9); `is` rows owe no verdict.

Other closures in the entries:

- `preamble` 49 (the guard and 32-bit-split code shared with 0x1F0, which owns it)
- `decode` 17 (the switch dispatch of each case region and of the PC-98 handlers)
- `structure` 7 (the not-registered guard and the ports 1-5 block that another entry owns)
- `parent` 3 (the ports 1-5 write block, owned by 0x1F1)
- `unseen` 164 (the state items the lister reaches: every place the drive model writes a
  register member outside the handler, one per member and function)
- one dictionary-level `layout` closure over the table frame lines 1042-1044

## Callees added to callees.json

16 decisions:

- `engine`: data_read, data_write, writecommand, deselect, select
- `writes`: execute_device_diagnostic, raise_irq, lower_irq, check_device_irq,
  PC98_IDE_UpdateIRQ, PIC_ActivateIRQ, PIC_DeActivateIRQ, host_reset_begin,
  host_reset_complete, IDE_PC98_Select
- `none:accessor`: match_ide_controller

No existing decision was changed.

## Documents

- Found, downloaded and added to `pkg/knowledge_index/datasheets.json`:
  ATA-ATAPI-1.raw.txt, "AT Attachment Interface for Disk Drives, X3T10/791D revision 4c",
  from the Internet Archive's ATA/ATAPI specification collection. The capture is
  `pdftotext -raw` 26.10.0 of the PDF; the PDF is `~/.local/state/scry/documents/ATA-ATAPI-1.pdf`
  and the capture beside it. Class `maker-guide`: the class set has no value for a standard
  of the manufacturers' committee (see QUESTIONS in the report).
- Tried and dropped, not left behind: ATA/ATAPI-7 Volume 1 revision 4b (the register
  volume; it has no Drive Address register, so ATA-1 covers the ten AT ports alone) and
  ATA/ATAPI-4 revision 18.
- Missing: a document for the PC-98 IDE selection ports 0x430, 0x432 and 0x435. MAME 0.289
  has no IDE use of those ports; bitsavers' NEC directory holds peripherals only; the 1986
  PC-9800 technical data book scan on archive.org predates IDE; no free NEC data book or
  datasheet index entry was found. Those three entries are `source: emulator`.
- NEEDS-OCR: none. The ATA-1 PDF has a text layer.

## Notes on the work

- The candidates file that came with the slice names DOSBox-X functions that do not exist
  (`ide_base_read_0`, `ide_base_write_0`, `ide_alt_read_0`, `ide_pc98_sel_read_430`). The
  real handlers are the six functions `ide_baseio_r/w`, `ide_altio_r/w` and
  `ide_pc98ctlio_r/w`; every line was re-read from the source. Some of the file's line
  numbers happen to point at the right code.
- `times.tsv` holds the first and the last epoch this session recorded. The first is the
  timestamp of the tool's first network answer; the session's own start was earlier and was
  not recorded, so the span is a lower bound.
