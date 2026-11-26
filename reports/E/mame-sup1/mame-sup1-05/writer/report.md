Todo cerrado. El informe de cierre, en el orden que fija el mandato:

---

**SLICE** — mame-sup1-05, lane mame-sup1. Dictionaries `mc68681` (registers) and `mc68681-commands` (command register), emulator `mame`.

**WRITTEN** — 14 entries, all of the slice.
- `mc68681.json`: `mc68681:register:0x0E:read` (start counter), `0x0F:read` (stop counter), `0x0E:write` (set output bits), `0x0F:write` (reset output bits).
- `mc68681-commands.json` (new file): `mc68681:command:0x00..0x0F`, `0x10..0x1F`, `0x20..0x2F`, `0x30..0x3F`, `0x40..0x4F`, `0x50..0x5F`, `0x60..0x6F`, `0x70..0x7F`, `0x80..0xBF`, `0xC0..0xFF`.

**NOT WRITTEN** — none.

**CHECK** — `rows check --partial`: `mc68681.json` exit 0, `mc68681-commands.json` exit 0. Both also exit 0 without `--partial`. `slice_complete.py` exit 0.

**DOCUMENTS** — `MC68681.raw.txt` was already in the table. Found, captured and added `XR68C681.raw.txt`: Exar XR68C681 datasheet rev 2.1.0 (September 1999), https://www.maxlinear.com/ds/xr68c681v210.pdf, archive http://web.archive.org/web/20250213183816/https://www.maxlinear.com/ds/xr68c681v210.pdf, class `maker-datasheet`, text `ocr` (the PDF's own text layer is a private font encoding and `pdftotext` returns noise; ocrmypdf 17.14.2 + tesseract 5.5.4, then `pdftotext -raw`). Original, OCR'd PDF and capture are in `~/.local/state/scry/documents/`. No `NEEDS-OCR`. Its command table is quotable; the bit-pattern column is garbled and the rows say so where it matters (row 5 of `0x80..0xBF`).

**OLD ENTRY WRONG** — No fact of the old entries is contradicted by the lines. What changes is provenance: the old `mc68681-commands.json` was emulator-only (`srcs` all `mame:`), while the Motorola datasheet documents the eight command values of `0x00..0x7F` and the Exar one the four of `0x80..0xFF`; all ten entries now rest on a document, the two XR ones on the `XR68C681` variant.

**QUESTIONS** — One decision a coordinator should rule on, not a check rule I believe wrong: `rows check` enforces "one entry owns a line" per file, so the commands dictionary owns MC68681 lines 1714-1786, which `mc68681.json`'s `0x02:write` (CRA) and `0x0A:write` (CRB) already hold as their official regions. The alternative was to quote only Table 4-5 (one line per command: "010 Reset Receiver"), which loses every effect the entries state. I chose the duplication and am reporting it; if the rule is meant to hold across the folder, the fix belongs to a plan that reshapes the CRA/CRB register entries.

**CALLEES** — None added, none changed. `start_ct`, `write_outport`, `set_ISR_bits`, `clear_ISR_bits`, `baud_updated`, `receive_register_reset`, `transmit_register_reset` and `rx_fifo_push` already had decisions and are used as they stand.

**Audit** — the read-only pass found four items; three stood and are fixed (the `agrees` on row 3 of `0x0E:read` became a `differs` note for MAME's clamp of a zero preload to 1; row 4 of `0x0F:read` now quotes lines 1149-1150 so its OP3 clause is inside its evidence; row 5 of `0xC0..0xFF` no longer asserts bit patterns its lines do not carry). The fourth pointed at a sentence I had already rewritten before it read the file.