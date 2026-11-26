# Counts, slice mame-e2-video-03 (tms9928a)

The list: 9 keys of the TMS9928A VDP, the eight write-only registers 0x00 to 0x07 and the
status register read through the same port as `0x00:read`. The dictionary `tms9928a` is
`source: official` on the Texas Instruments TMS9918A/TMS9928A/TMS9929A Video Display
Processors data manual of November 1982 (capture `TMS9918.raw.txt`, an OCR layer).

Written: all 9 listed keys. Not written: none.

Rows by party:

- `doc`: 50
- `mame`: 14 notes (2 `differs`, 2 `absent`, 10 `extra`), and 53 `agrees` closures plus one
  `structure` verdict? (see below; the closures are not rows).

Verdicts by class, over the 20 `doc` rows whose subject is not `is`:

- `agrees`: every one of them, through 53 closures (several places per row where a register's
  value is masked, stored and then used).
- `differs`: 2 notes (register 0 bit 7: the external-video flag only makes pen 0 transparent;
  status coincidence: pixels wholly outside the active area are not counted).
- `absent`: 2 notes (register 0 bit 7: no A-Y/B-Y output; register 1 bit 0: the 4/16K
  selection is never read, the RAM size comes from the machine configuration).
- `extra`: 10 notes (the M3 table-base masks, the eight mode names, the trace switches, the
  reset clearing all eight registers, the sprite disable on blank or M1, the bit numbering of
  the emulator).

Calleys added to the lane's `callees.json`: `mame:update_backdrop` open, `mame:update_table_masks`
open, `mame:rgb_t` none:libc, `mame:m_out_int_line_cb` engine. The dictionary header's `engine`
holds `set_pen_color` and `m_out_int_line_cb`. No existing decision was changed.

Documents: found one, the maker's data manual, already captured at
`~/.local/state/scry/documents/TMS9918.raw.txt`; added to the lane's document table
`pkg/knowledge_index/datasheets.json`. Its OCR PDF (`TMS9918.ocr.pdf`, OCRmyPDF 17.14.2) and
capture were re-derived here: `pdftotext -raw` 26.10.0 of that PDF is byte-identical to the
capture, whose digest the table now holds. No NEEDS-OCR.

Merged keys: none. The nine listed keys are distinct; no ranged covering entry exists.
