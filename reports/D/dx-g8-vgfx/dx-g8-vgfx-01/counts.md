# vgfx slice dx-g8-vgfx-01: counts

Dictionary: vgfx.json (kind register, scope vgfx), in
`~/.local/state/scry/kb-groups/lanes/dx-g8-vgfx/pkg/knowledge_rows/`.

## Entries

Written: 12.

vgfx:register:0x3CE, 0x3CF, 0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09.

Not written: none.

No `merged.tsv`: every listed key is its own entry, since the document gives each
register its own section (2-78 to 2-88).

## Rows

Rows 89, quotes 95.
By party: doc 73, dosbox-x 16.

Notes of dosbox-x by `vs`: place 2, extra 12, differs 1, absent 1.

Verdict closures: agrees 57, unfollowed 4.
Other closures: layout 36, decode 26, structure 26, parent 10, unseen 25.

Official lines of the declared range 12422-12689: 268, all owned by an entry; none
closed at dictionary level; none owned by another file; none unowned.

## Callees added to pkg/knowledge_rows/callees.json

No decision that was already there was changed.

- dosbox-x:VGA_SetupHandlers engine
- dosbox-x:VGA_DetermineMode engine
- dosbox-x:VGA_ComplexityCheck_ODDEVEN engine
- dosbox-x:RasterOp engine
- dosbox-x:setf engine
- dosbox-x:IO_RegisterWriteHandler engine
- dosbox-x:IO_RegisterReadHandler engine
- dosbox-x:IO_FreeWriteHandler engine
- dosbox-x:IO_FreeReadHandler engine
- dosbox-x:write_p3cf engine
- dosbox-x:read_p3cf engine
- dosbox-x:VGA_Generic_Read_Handler open
- dosbox-x:gfx none:macro

## Documents

Found and added: IBM PS/2 Hardware Interface Technical Reference, Common Interfaces
(October 1990), IBM document 84F9735. Capture `PS2-HITR-Common-Interfaces-Oct90.raw.txt`
(pdftotext -raw over the Paper Capture OCR layer), PDF in
`~/.local/state/scry/documents/`. Added to the lane's
`pkg/knowledge_index/datasheets.json` with class maker-guide, text ocr,
url the bitsavers mirror, archive the archive.org download.

NEEDS-OCR: none. The document's text layer is quotable line for line; OCR glyphs it
gets wrong (0 printed as e or a, `/` as `l`) are named in the affected rows.

## Where the old entry is wrong

- Old 0x09 "not implemented (S3 extension)": DOSBox-X forwards index 9 to the SVGA
  handler when one is installed (write_p3cf 206-209, read_p3cf 241-242); only with no
  handler does it log and ignore. "not implemented" contradicts the forward.
- The candidates.md pointer is right about the functions and their entry lines; every
  line it named was verified in the source.
