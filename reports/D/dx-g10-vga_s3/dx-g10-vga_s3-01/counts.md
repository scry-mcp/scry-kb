# vga_s3, slice 01: counts

Dictionary: `vga_s3` (pkg/knowledge_rows/vga_s3.json), kind register, scope vga_s3.

## Entries

- Written: 24 entries, covering all 28 keys of entries.tsv.
  Five entries are ranged because the document gives one description for the keys
  together: `0x24..0x26`, `0x36..0x37`, `0x46..0x47`, `0x48..0x49`. The listed keys inside
  those ranges need no `merged.tsv` line, so no `merged.tsv` is written.
- Not written: none of this slice's list.

## Rows

| party | rows |
|---|---|
| doc | 76 |
| dosbox-x | 25 |

## Verdicts

| class | count |
|---|---|
| agrees (closures) | 26 |
| unfollowed (closures) | 1 |
| differs (notes) | 17 |
| absent (notes) | 0 |
| extra (notes) | 4 |
| place (notes) | 4 |

Other closures: structure 42, layout 11, parent 4, unseen 1.

## Callees added to callees.json

`engine` (a function the dictionary does not cover, so a call to it owes no row):
VGA_DetermineMode, VGA_SetupHandlers, VGA_StartResize, VGA_CheckScanLength,
VGA_ActivateHardwareCursor, VGA_StartUpdateLFB, VGA_RenderOnDemandUpTo, VGA_SetMode,
SD3_Reset, and the six port hooks: vga_crtc.cpp write_p3d5 and read_p3d5, vga_seq.cpp
write_p3c5 and read_p3c5, vga_attr.cpp write_p3c0 and read_p3c1.

`none:accessor`: has_pcibus_enable, crtc, seq, attr.

No existing decision was changed.

## Documents

- Found and added to pkg/knowledge_index/datasheets.json:
  - S3 86C928 GUI Accelerator data book, DB02-C, September 1992 (capture DB02-C_S3_86C928_GUI_Accelerator_Sep92.raw.txt). Maker datasheet, OCR text layer, pdftotext -raw 26.10.0. 202 pages.
  - S3 Trio32/Trio64 integrated graphics accelerators data book, DB014-B, March 1995 (capture DB014-B_Trio32_Trio64_Graphics_Accelerators_Mar1995.raw.txt). Maker datasheet, OCR text layer, pdftotext -raw 26.10.0.
- Used for CR2D, CR2E and CR2F only: the 86C928 book does not describe those three.
- Missing: none. NEEDS-OCR: none.
