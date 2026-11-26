# vattr, slice dx-g8-vattr-01

## Entries written

8 (every key of `entries.tsv`, 23 listed keys):

- `vattr:register:0x3C0` address register
- `vattr:register:0x3C1` attribute read port
- `vattr:register:0x00..0x0F` palette registers (one ranged entry covers the 16 listed keys
  0x00-0x0F; no `merged.tsv` line is needed, the range already holds each of them)
- `vattr:register:0x10` attribute mode control
- `vattr:register:0x11` overscan color
- `vattr:register:0x12` color plane enable
- `vattr:register:0x13` horizontal pel panning
- `vattr:register:0x14` color select

## Entries not written

None.

## Rows by party

- `doc` rows: 42
- `dosbox-x` notes: 19

## Verdicts by class

- `agrees` closures: 32
- notes `extra`: 18
- notes `differs`: 1
- notes `absent`: 0
- `unfollowed`: 0

Other closures: `structure` 29, `parent` 2, `layout` 1.

## Callees added

Seven decisions, all new (none changed):

- `dosbox-x:attr` `none:macro`
- `dosbox-x:VGA_ATTR_SetPalette` `writes`
- `dosbox-x:VGA_SetBlinking` `engine`
- `dosbox-x:VGA_DetermineMode` `engine`
- `dosbox-x:VGA_ComplexityCheck_ODDEVEN` `engine`
- `dosbox-x:VGA_StartResize` `engine`
- `dosbox-x:VGA_SetupHandlers` `engine`

## Documents

- Found: IBM Personal System/2 Hardware Interface Technical Reference, **Video Subsystems**,
  September 1992 (42G2193), bitsavers. Text layer present; captured with `pdftotext -raw`
  26.10.0. Class `maker-guide`, text `ocr` (the layer carries OCR glyph errors such as `03CO`
  for 03C0, `SO-column` for 80-column, `Nole` for Note; the doubtful ones that change meaning
  are noted in the rows).
- Added: `PS2-Video-Subsystems.raw.txt` with its PDF in `~/.local/state/scry/documents/`, and
  its row in this package's `knowledge_index/datasheets.json`.
- NEEDS-OCR: none.
- Missing: none.
