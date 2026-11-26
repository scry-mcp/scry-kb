# dx-g10-vga_xga-04 counts

Dictionary: `vga_xga` (vga_xga.json in pkg/knowledge_rows). Emulator: dosbox-x. Document: the
S3 ViRGE datasheet capture (S3-ViRGE.raw.txt), already in the document table; none found, none
missing, no NEEDS-OCR.

## Entries written

17 entries written, covering all 28 listed keys:

- 0xA4F4 mono pattern fg color, with 0xA8F4 and 0xACF4 merged into it
- 0xA4F8 source background color
- 0xA4FC source foreground color
- 0xA500 command set, with 0xA900 and 0xAD00 merged into it
- 0xA504 rectangle width/height, with 0xA904 and 0xAD04 merged into it
- 0xA508 rectangle source xy, with 0xA908 and 0xAD08 merged into it
- 0xA50C rectangle dest xy, with 0xA90C and 0xAD0C merged into it
- 0xA96C line draw endpoints
- 0xA970 line draw x delta
- 0xA974 line draw x start
- 0xA978 line draw y start
- 0xA97C line draw y count
- 0xAD68 polygon right x delta
- 0xAD6C polygon right x start
- 0xAD70 polygon left x delta
- 0xAD74 polygon left x start
- 0xAD78 polygon y start

0xACF0 (mono pattern background color, 2D Polygon group) is merged into the existing entry
0xA4F0, written by an earlier slice; the datasheet describes it there with A4F0 in one row.
The 11 merged keys are recorded in `merged.tsv`.

Not written: none of the listed keys.

## Rows by party

- official (`doc`): 78 rows
- dosbox-x: 10 notes (5 `extra`, 5 `differs`)
- total: 88 rows

## Verdicts by class

- `agrees` closures: 28 places
- `unfollowed` closures: 18 places (the Command Set bit-behaviour rows, AE included; the
  behaviour is in the drawing engine, which the callee table hands to the engine)
- `differs` notes: 5 (the sign bits of LXEND0_END1, bit 31 plus bits 13-11 of LYSTART and LYCNT,
  TP honoured in a rectangle fill, and the Command Set register kept per group instead of shared)
- `extra` notes: 5 (A8F8/ACF8, A8FC/ACFC, A904/AD04, A908/AD08, A90C/AD0C)

## Callees added

21 decisions in callees.json: the three `*_validate_port` accessors (`none:accessor`), twelve
`set__*` setters (`writes`), and the six `XGA_ViRGE_*_Execute` / `_deferred` functions (`engine`,
also named in the dictionary header's `engine` list).

## Header changes

The dictionary's `official` ranges for S3-ViRGE.raw.txt gained the line ranges of the sections
this slice writes (8986-8987 and 9192-9597, excluding page headers, power-on lines and bit
diagram rulers). No existing range was changed.
