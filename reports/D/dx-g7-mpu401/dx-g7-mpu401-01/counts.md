# mpu401: what this slice wrote

## Entries

Written: 7 entries, covering the 22 listed keys.

| Entry | Covers (listed keys) | Source |
|---|---|---|
| `mpu401:register:0x330` | 0x330 | official |
| `mpu401:register:0x331` | 0x331 | official |
| `mpu401:register:0x2A20..0x2A2F` | 0x2A20 to 0x2A2F (16 keys) | emulator |
| `mpu401:register:0xC8D2` | 0xC8D2 | emulator |
| `mpu401:register:0xC9D2` | 0xC9D2 | emulator |
| `mpu401:register:0xE0D0` | 0xE0D0 | emulator |
| `mpu401:register:0xE0D2` | 0xE0D2 | emulator |

Not written: none.

The 16 IMF keys are one ranged entry, as the mandate asks when the emulator gives
one handler for a bank of identical ports. The range holds every listed key, so no
`merged.tsv` line is owed and the file is not written.

The listed ids spell the ports with four hex digits (`0x0330`); the format's
canonical key is two or more upper-case hex digits, so the entries are
`mpu401:register:0x330` and the rest.

## Rows

- By party: 10 `doc`, 27 `dosbox-x`.
- Of dosbox-x: 21 notes `extra`, 6 `place`; 12 closures `agrees`.
- Of doc, the entry closures: 6 `layout`; the header closes 8 lines (`key`, `see-also`).

Verdicts by class: `agrees` 12 (on 6 doc rows, at 1 to 3 places each). No `differs`,
no `absent`, no `unfollowed`.

## Callees

Added to `pkg/knowledge_rows/callees.json`, all `engine` (the behaviour is the
command dictionary's or the MIDI engine's, not an entry of this dictionary):
`PIC_DeActivateIRQ`, `MPU401_WriteCommand`, `MPU401_WriteData`,
`MPU401_EOIHandlerDispatch`. No decision already in the table was changed.

## Documents

Found: Roland MPU-401 Technical Reference Manual, version 1.5 (CPU 1.5A). The
capture is `MPU401-TRM.raw.txt` (pdftotext -raw 26.10.0 of the OCR'd PDF), kept in
`~/.local/state/scry/documents/`; its row was added to
`pkg/knowledge_index/datasheets.json`.

Its programming model is declared at lines 267-289 (the Signal Definition table of
the port decode) and 2141-2149 (the status bits and the reset read).

Missing: none for the MPU-401. NEEDS-OCR: none.

## Review

`rows check --partial` exit 0; `rows check` exit 0. The read-only audit reported
three findings; all three stood and were fixed: the SB16 range contradicted the
comment that named C8D2/C9D2, an `extra` note on the status bits was not extra,
and one note was carried by lines other than its own.
