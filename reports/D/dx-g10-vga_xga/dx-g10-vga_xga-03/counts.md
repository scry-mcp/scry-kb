# dx-g10-vga_xga-03 — counts

Dictionary: `vga_xga` (register), package `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-g10-vga_xga/pkg/knowledge_rows/vga_xga.json`.
Listed keys: 28. Entries written: 14, holding 15 keys; 13 listed keys covered by `merged.tsv`; 0x83D5 lies inside the range 0x83D4..0x83D5.

## Entries written

| Entry key | Name | Listed keys it covers |
|---|---|---|
| 0x8EE8 | destination X and step | 0x8EE8 |
| 0xB2E8 | color compare | 0xB2E8 |
| 0xB6E8 | background and fg mix | 0xB6E8, 0xBAE8 |
| 0xBEE8 | indexed register select | 0xBEE8 |
| 0xE2E8 | pixel data transfer | 0xE2E8 |
| 0x83D4..0x83D5 | CRTC index and data | 0x83D4, 0x83D5 |
| 0xA4D4 | source base address | 0xA4D4, 0xA8D4, 0xACD4 |
| 0xA4D8 | destination base address | 0xA4D8, 0xA8D8, 0xACD8 |
| 0xA4DC | left and right clipping | 0xA4DC, 0xA8DC, 0xACDC |
| 0xA4E0 | top and bottom clipping | 0xA4E0, 0xA8E0, 0xACE0 |
| 0xA4E4 | source and dest stride | 0xA4E4, 0xA8E4, 0xACE4 |
| 0xA4E8 | mono pattern low dword | 0xA4E8, 0xACE8 |
| 0xA4EC | mono pattern high dword | 0xA4EC, 0xACEC |
| 0xA4F0 | mono pattern bg color | 0xA4F0 |

Not written: none. Every listed key is written, ranged or covered in `merged.tsv`.

## Rows

- `doc` rows: 45, of which 22 are `on: is` (advice, no verdict owed) and 23 owe a verdict.
- Emulator notes: 5 (2 `differs`, 3 `extra`; no `absent`).
- Closures: 35 `agrees` (one verdict over 23 rows) and 31 `structure`.

## Verdicts

- as documented (`agrees`, one or more closures each): 21 rows.
- differs: 2 rows — 0x8EE8 row 3 (bits 13-12 kept), 0xB2E8 row 3 (width follows the colour depth).
- absent: 0.
- extra notes: 3 — 0xE2E8 rows 3 and 4 (newline flag, ViRGE image transfer port), 0x83D4 rows 5 (bytes above the second of a longer write).

## Callees added (12; no existing decision changed)

`XGA_VIRGE_2D_ALL` writes; `XGA_DrawWait` writes; `vga_write_p3d4` writes; `vga_write_p3d5` writes;
`XGA_Write_Multifunc` open; `set__src_base`, `set__dst_base`, `set__left_right_clip_00dc`,
`set__top_bottom_clip_00e0`, `set__src_dest_stride_00e4`, `set__mono_pat_dword`,
`set__mono_pat_bgcolor` open.

## Documents

- Found and added: S3 ViRGE Integrated 3D Accelerator, DB019-B, August 1996 (bitsavers, archive.org
  copy) as `S3-ViRGE.pdf` and the `pdftotext -raw` capture `S3-ViRGE.raw.txt` in
  `~/.local/state/scry/documents/`, with its row in the package's `knowledge_index/datasheets.json`.
  Its text is an OCR layer; the capture is readable line by line.
- Used, already held: `S3-Trio64.raw.txt` (DB014-B) and `S3-Trio64VPlus.raw.txt` (DB018-A).
- Missing: none. No NEEDS-OCR.
