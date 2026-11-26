# dx-g7-mpu401-cmd-01, mpu401-commands

## Entries

Written: 19 entries, covering the 25 keys of entries.tsv.

- 0x00..0x2F (range), 0x3F, 0x8E, 0x8F, 0x94, 0x95, 0xA0..0xA7 (range), 0xAB, 0xAC,
  0xAD, 0xAF, 0xB1, 0xB8, 0xB9, 0xC2..0xC8 (range), 0xD0..0xD7 (range), 0xDF,
  0xE0..0xEF (range), 0xFF.

Not written: none.

Merged (merged.tsv): 0xC3, 0xC4, 0xC5, 0xC6, 0xC7, 0xC8 are held by the ranged entry
`0xC2..0xC8`, because the manual gives one paragraph and one table for the whole range.
0xC2 needs no line: the covering key already holds it.

## Rows

- 68 rows: 59 `doc`, 9 `dosbox-x`.
- `doc` rows by subject: 40 `is`, 19 `write`.
- Verdicts on the 19 `write` rows, all `dosbox-x`: 13 rows `agrees` (24 closures),
  6 rows `differs` (8 notes, since $E0..$EF departs in three parts), and 1 `extra`
  note beside the `agrees` of $B8 (its all-notes-off).
- Closures: 24 `agrees`, 16 `structure`, 2 `layout`.
- Quotes: 87.

## Callees

Added 10 decisions to `callees.json`, all `engine` (the MPU-401's own queue, timer and
PIC machinery, which this dictionary does not cover): MIDI_RawOutByte, QueueByte,
ClrQueue, MPU401_Reset, MPU401_Event, MPU401_ResetDone, PIC_AddEvent,
PIC_RemoveEvents, PIC_ActivateIRQ, PIC_DeActivateIRQ. No existing decision changed.

## Documents

- Found: the Roland MPU-401 Technical Reference Manual, version 1.5 (capture
  `MPU401-TRM.raw.txt`, `pdftotext -raw`, text layer, OCR quality). The capture was
  already in `~/.local/state/scry/documents/`; its row was already in the document
  table of the sibling `dx-g7-mpu401` package and was copied into this package's
  `knowledge_index/datasheets.json` with the same digests.
- Added: that row, to `pkg/knowledge_index/datasheets.json`.
- NEEDS-OCR: none.
- Not declared as programming model: the manual's §5.1 per-bit descriptions
  (lines 564-694) and the §5.11 front matter, so they are outside this dictionary's
  official ranges rather than half-quoted. The OCR of §5.11 ($FF) and §5.10 ($DF)
  interleaves two columns; the rows say so.
