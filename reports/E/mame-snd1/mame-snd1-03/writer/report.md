SLICE
mame-snd1-03: the YM3526 device and its registers, MAME only, covered by one official document.

WRITTEN (14)
- `chip:device:ym3526`
- `ym3526:register:` 0x01, 0x02, 0x03, 0x04, 0x08, 0xBD, 0xA0..0xA8, 0xB0..0xB8, 0xC0..0xC8, 0x20..0x35, 0x40..0x55, 0x60..0x75, 0x80..0x95
- Rows: 58 `doc` and 22 `mame`. The `mame` notes are 17 `extra`, 2 `differs`, 2 `absent` and 1 `place`. There are 34 `agrees` verdicts and none `unfollowed`.

NOT WRITTEN
None. The previous slice left these unwritten as NEEDS-OCR; the document now exists (see DOCUMENTS).

CHECK
Every exit code read from the command itself, not from a `tail`.
- `ym3526-device`: `check --partial` rc=0, `check` rc=0 (82 items, 0 open, 0 faults).
- `ym3526`: `check --partial` rc=0, `check` rc=0 (235 items, 0 open, 0 faults).
- The check went red on purpose in a broken copy (`agrees` moved to a line with no effect, a quote moved off its lines) and stayed green only on the real files.
- Audit (`opt-postwork-auditor`, sonnet): device file, no findings. Register file, 4 findings, all four where an `agrees` block lacked the line that links the bit to its use. I checked each against the source, added the missing lines, and re-ran `check` green:
  - 0xBD AM depth: `ymfm_opl.cpp` 251 and 270.
  - 0x08 NOTE SEL: `ymfm_opl.cpp` 302.
  - 0x08 CSM: `ymfm_fm.ipp` 1515-1522.
  - 0xC0 connection: `ymfm_fm.ipp` 941-951.
- Two doubtful points the auditor raised also fixed: the 0x80 note now says "turns a stored sustain level of 15 into 31 before shifting it left by 5". The device rows that name a terminal (clock, IRQ, IC, MO) now quote the terminal's heading line as well.
- Not done: a second audit pass. The mandate asks for one.

DOCUMENTS
- Found and added: `YM3526.raw.txt`, the Yamaha YM3526 FM Operator Type-L data sheet, catalog LSI-2135260, 10 pages, class `maker-datasheet`.
  - Source: archive.org item `yamaha_ym3526_OPL`, `_text.pdf`.
  - The text layer is archive.org's OCR, so the table says `text: ocr`, `pdftotext -raw` 26.10.0.
  - I ran no OCR myself.
  - The second URL is the item's details page. An independent copy of ten page images exists at funet.fi (no text layer); I did not compare it with the archive.org pages.
  - PDF and capture are in `~/.local/state/scry/documents/`; the row is in `pkg/knowledge_index/datasheets.json`.
- The capture's register table is partly garbled. Rows that rest on it say so: the lost signal levels, the Cyrillic glyphs, the vibrato depths `0 = 74, 1 = 146`, and the stray `T`. The bit positions are only in the page image, so no row states them.
- Also looked at: the 1987 Yamaha LSI catalog on bitsavers has a YM-3526 page, but it is sales text with no register map, so I did not use it. alldatasheet.com answered 403.
- NEEDS-OCR: none.

OLD ENTRY WRONG
I found no contradiction between the lines and the old dictionary. The old claims I compared all hold: the read at offset 1 returns 0xFF, status bits 1 and 2 are forced to 1, bit 5 of 0x01 enables no waveform select, and the timer 2 step is four times the timer 1 step.

QUESTIONS
None. No rule of the check blocked a row.

CALLEES
Added to `callees.json` in `pkg/knowledge_rows`, none changed. The full list is in `counts.md`.
- The call shapes follow what `mame-snd2` already decided:
  - `writes`: `keyonoff`, `set_reset_status`, `update_timer`, `ymfm_set_timer`, `ymfm_set_busy_end`, `ymfm_update_irq`, `fill_n`.
  - `open`: `read_status`, `status`, `write_address`, `write_data`.
  - `none:accessor`: the `ymfm_opl.h` accessors. `ymfm_sync_*` are `engine`.
- Three file-specific keys, because the pilot already decided the bare names for another chip:
  - `mame:3rdparty/ymfm/src/ymfm_opl.cpp write` = writes
  - `mame:3rdparty/ymfm/src/ymfm_fm.ipp write` = writes
  - `mame:3rdparty/ymfm/src/ymfm_opl.cpp reset` = writes
- Merge risk for the coordinator: `core-sound` decided `keyonoff`, `set_reset_status` and `update_timer` as `open`, `mame-snd2` as `writes`, and I followed `mame-snd2`. My `ymfm_opl.cpp reset` key would also change how a `reset` call in that file reads for the OPL2 and OPL3 dictionaries.

I also saved `counts.md`, `times.tsv`, `check-*.txt` and `review-ym3526.txt` / `review-ym3526-device.txt` in the slice folder. The dictionaries are `pkg/knowledge_rows/ym3526.json` and `ym3526-device.json`.