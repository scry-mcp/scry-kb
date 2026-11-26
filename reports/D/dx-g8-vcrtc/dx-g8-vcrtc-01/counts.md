# vcrtc, slice dx-g8-vcrtc-01

## Entries

- Written: 27 entries of the dictionary `vcrtc`: `0x3D4` (which covers the listed key `0x3D5`, recorded in `merged.tsv`), `0x19` and `0x00` through `0x18`.
- Not written: none.

## Rows

- 112 rows: 88 `doc`, 24 `dosbox-x`; no `mame` (the dictionary declares DOSBox-X only).
- Notes by class: `differs` 3, `extra` 21. Verdicts by closure: `agrees` 34 (over 34 rows).
- Quotes: 119.

## Closures

- `agrees` 34, `key` 50, `structure` 53, `parent` 1.
- Official capture: 72 declared ranges; 391 non-blank official lines, all owned by an entry or closed in the header.

## Callees added

Thirteen decisions, none changed: `crtc` none:macro, `GCC_UNLIKELY` none:macro, `abs` none:libc, `VGA_StartResize` engine, `VGA_RenderOnDemandUpTo` engine, `VGA_CheckScanLength` engine, `VGA_CheckAddrShift` engine, `VGA_SetupDrawing` engine, `page_flip_debug_notify` engine, `write_p3d5` engine, `read_p3d5` engine, `PIC_RemoveEvents` engine, `PIC_DeActivateIRQ` engine.

## Documents

- Found and added: IBM Personal System/2 Hardware Interface Technical Reference, Video Subsystems (42G2193), September 1992, class `maker-guide`, text `ocr` (pdftotext's text layer of the bitsavers scan, with the OCR's usual confusions of `B`, `D`, `0` and `8`).
  - PDF: `~/.local/state/scry/documents/IBM-VideoSubsystems-42G2193.pdf`
  - Capture: `~/.local/state/scry/documents/IBM-VideoSubsystems-42G2193.raw.txt`
  - Row added to the lane's `pkg/knowledge_index/datasheets.json`, capture name `IBM-VideoSubsystems-42G2193.raw.txt`.
- NEEDS-OCR: none.
- The pre-existing table's MC6845 and SY6545 captures were not used: their register maps (0x10-0x13 light pen and start address) are not the VGA CRTC's.
