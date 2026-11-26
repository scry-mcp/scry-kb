# Counts of slice dx-g8-vseq-01 (dictionary `vseq`)

## Entries

Written (7 of 7):

- `vseq:register:0x3C5` sequencer data
- `vseq:register:0x3C4` sequencer address
- `vseq:register:0x00` reset
- `vseq:register:0x01` clocking mode
- `vseq:register:0x02` map mask
- `vseq:register:0x03` character map select
- `vseq:register:0x04` memory mode

Not written: none. No key of `entries.tsv` was merged; the seven keys are one entry each.

## Rows by party

- `doc`: 35
- `dosbox-x`: 13 (10 `extra`, 2 `place`, 1 `differs`)

## Verdicts on the doc rows

- `agrees`: 13 rows (29 `agrees` closures, 6 places at most per verdict)
- `unfollowed`: 2 rows (Memory Mode CH4 and OE, through `VGA_SetupHandlers` and
  `VGA_ComplexityCheck_ODDEVEN`)
- `differs`: 1 row (Sequencer Address, the index mask)
- `absent`: 0
- `is` rows owing no verdict: 19

Other closures: `layout` 13 (official figure lines), `parent` 16 (the shared data-port
preamble and the render-on-demand call), `structure` 9, `log` 2, `key` 2.

Official lines: 257 declared in the dictionary's `official`, every one held by an entry's
region, none closed at dictionary level, none unowned.

## Callees added to the lane's table

`seq` → `none:macro`; `VGA_RenderOnDemandUpTo`, `VGA_StartResize`, `VGA_SetupHandlers`,
`VGA_ComplexityCheck_MAP_MASK`, `VGA_ComplexityCheck_ODDEVEN`, `IO_RegisterWriteHandler`,
`IO_RegisterReadHandler`, `setf` → `engine`; the first seven and `setf` also named in the
dictionary header's `engine`, which is what closes their calls. No existing decision changed.

## Documents

- Found and added: IBM, *PS/2 Hardware Interface Technical Reference, Video Subsystems*
  (42G2193, September 1992), text layer, `pdftotext -raw`, 444 pages. URL and mirror in the
  lane's `knowledge_index/datasheets.json`; PDF and capture in `~/.local/state/scry/documents/`
  as `IBM-PS2-Video-Subsystems-42G2193.{pdf,raw.txt}`. The sequencer section (2-44 to 2-52) is
  the dictionary's official region.
- `NEEDS-OCR`: none.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review`: 13 findings.
Fixed 10: the SH4 and SL sentences (dropped condition and hedges), the Map Mask "can", the
Character Map Select alphanumeric qualifier, the screen-off verdict (now cites the store too)
plus an `extra` for `ignore_sequencer_blanking`, the index-mask note changed from `extra` to
`differs`, three `agrees` widened to the lines that compute the font selection, the Memory
Mode CH4 verdict widened to the store, and the Character Map A table quote widened to its map
column.
Kept 3, each re-read before keeping: the closures that cite a store for a row whose sentence
says the bit is stored (the mandate closes such a row on the store, the purpose being the
document's); and the two `unfollowed`, which the mandate defines as a call the table does not
follow through which the behaviour goes.

## Times

See `times.tsv`. The start is the timestamp of the first file the session wrote; no
`date +%s` was taken before the first command.
