# mame-e2-video-04, dictionary v9938

## Entries

- Written: 49 of 49. Twenty-four control registers `0x00` to `0x17`, fifteen command
  registers `0x20` to `0x2E`, and the ten status registers `0x00` to `0x09` read from the
  same port, told apart by `access`.
- Not written: none. No `merged.tsv`: no listed key is covered by a ranged entry.

## Rows

- 200 rows: 164 `doc`, 36 `mame`.
- `doc`: 110 `is`, 39 `write`, 10 `read`, and the four `bit` rows of R#0 that carry a
  verdict.
- `mame` notes by class: 24 `extra`, 10 `differs`, 2 `absent`.
- Closures: 50 `agrees`, 92 `structure`, 2 `build`, and the dictionary's 54 `layout` and 9
  `see-also` over the chapter's headings, table frames and introductory prose.
- Quotes: 234. Official lines declared: 383, of which 261 are owned by an entry and 122 are
  closed by the dictionary; none unowned.

## Verdicts by class (on the 53 doc rows whose subject is not `is`)

- `agrees`: 45 rows.
- `differs` or `absent`: 8 rows, and four more `differs` notes sit on `is` rows.
- `absent`: 2, both in R#0 (bit 6 DG and bit 5 IE2, neither read anywhere in the device).
- `extra`: 24 emulator notes.

## Callees

- Added: `mame:check_int` = `open` (its body is a region of R#0 and of R#1),
  `mame:position_offset` = `none:accessor`, `mame:cpu_to_vdp`, `mame:command_unit_w`,
  `mame:vdp_to_cpu` and `mame:rand` = `engine`, with the names added to the dictionary's
  `engine` list.
- Already present and used: `mame:set_mode` = `open`, `mame:LOGMASKED` = `none:log`,
  `mame:m_int_callback` = `engine` (added to the dictionary's `engine` list here).
- No earlier decision was changed.

## Documents

- Used: `V9938.raw.txt`, the V9938 MSX-VIDEO Technical Data Book (ASCII Corporation and
  Nippon Gakki), as the MSX Assembly Page's transcription of the maker's manual. A text
  layer, made with the local `html-text.py` recipe from the transcription page.
- Added to `pkg/knowledge_index/datasheets.json` with its URL, a Wayback copy, the digest of
  the page it was captured from and the capture digest.
- No `NEEDS-OCR`; nothing from `unreadable.txt`.

## What the lines of the capture show that the old dictionary could not

- R#4's line repeats R#10's pattern (`00000A16A15A14`), while MAME keeps six bits for it
  (mask `0x3f`); the entry states both, and the row on the mask is a `differs`.
- R#6's line carries R#11's title ("sprite attribute table base address register high"); the
  entry states the title as the capture gives it and the bits as its own line draws them.
