# mame-sup1-05 counts

## Entries

- Listed in `entries.tsv`: 14 lines, which are 4 register entries (keys 0x0E and 0x0F, each
  read and written) and 10 command entries.
- Written: 14. Four in `pkg/knowledge_rows/mc68681.json`
  (`mc68681:register:0x0E:read`, `0x0F:read`, `0x0E:write`, `0x0F:write`) and ten in
  `pkg/knowledge_rows/mc68681-commands.json` (keys `0x00..0x0F`, `0x10..0x1F`, `0x20..0x2F`,
  `0x30..0x3F`, `0x40..0x4F`, `0x50..0x5F`, `0x60..0x6F`, `0x70..0x7F`, `0x80..0xBF`,
  `0xC0..0xFF`).
- Not written: none.
- Merged keys: none. No key of the list is covered by another entry's range, so there is no
  `merged.tsv`.

## Rows

- `doc` rows: 59 (15 in `mc68681.json`, 44 in `mc68681-commands.json`).
- `mame` notes: 15 (2 in `mc68681.json`, 13 in `mc68681-commands.json`).

## Verdicts, by class

- `agrees` closures: 17 (9 in `mc68681.json`, of which one is `nothing`; 8 in
  `mc68681-commands.json`).
- `differs` notes: 13 (2 in `mc68681.json`, 11 in `mc68681-commands.json`).
- `absent` notes: 2 (both in `mc68681-commands.json`, for the two XR68C681 standby commands).
- `unfollowed`: 0.

## Callees

- Added: none.
- Changed: none. `start_ct`, `write_outport`, `set_ISR_bits`, `clear_ISR_bits`, `baud_updated`,
  `receive_register_reset`, `transmit_register_reset` and `rx_fifo_push` already had a decision
  and this slice uses them as they stand.

## Documents

- `MC68681.raw.txt` was already in the document table (Motorola MC68681 datasheet, OCRO'd
  capture).
- `XR68C681.raw.txt` was found and added: Exar XR68C681 CMOS dual channel UART datasheet, rev
  2.1.0 (September 1999), https://www.maxlinear.com/ds/xr68c681v210.pdf, archive copy
  http://web.archive.org/web/20250213183816/https://www.maxlinear.com/ds/xr68c681v210.pdf,
  class `maker-datasheet`, text `ocr` (the PDF's own text layer is a private font encoding and
  pdftotext returns noise; ocrmypdf 17.14.2 + tesseract 5.5.4, then `pdftotext -raw`). The PDF,
  the original and the capture are in `~/.local/state/scry/documents/` as `XR68C681.pdf`,
  `XR68C681.orig.pdf` and `XR68C681.raw.txt`.
- NEEDS-OCR: none.
- The OCR of the XR68C681 is quotable for the command table (its prose comes out clean); the bit
  pattern column of Table 3 and Table 10 is garbled, and the rows say so where it matters.

## Times

`times.tsv` holds the start and the end as `date +%s`. The start was not taken with `date +%s`
at launch: it is the birth time of the session's own transcript file,
`writer/stream.jsonl`, which is the closest record of when the session began.
