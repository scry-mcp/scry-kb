SLICE

dx-g7-mpu401-cmd-01, dictionary `mpu401-commands` (kind `command`, scope `mpu401`), emulator DOSBox-X, official document the Roland MPU-401 Technical Reference Manual (capture `MPU401-TRM.raw.txt`).

WRITTEN

19 entries covering all 25 listed keys: `0x00..0x2F` (as the manual's mode commands are one range), `0x3F`, `0x8E`, `0x8F`, `0x94`, `0x95`, `0xA0..0xA7`, `0xAB`, `0xAC`, `0xAD`, `0xAF`, `0xB1`, `0xB8`, `0xB9`, `0xC2..0xC8`, `0xD0..0xD7`, `0xDF`, `0xE0..0xEF`, `0xFF`. `merged.tsv` carries the six lines for 0xC3..0xC8 (0xC2 is already inside the covering key).

68 rows (59 doc, 9 DOSBox-X), 87 quotes. 13 doc rows closed `agrees` (24 closures), 6 judged `differs` (8 notes: `$E0..$EF` departs in three parts), and one `extra` note for the all-notes-off of `$B8`.

NOT WRITTEN

None.

CHECK

`rows check --partial` on `mpu401-commands.json`: exit 0 (19 entries, 472 items, open 0, faults 0; official lines 247, none unowned). The full check without `--partial` is also exit 0.

DOCUMENTS

Found: the MPU-401 Technical Reference Manual v1.5, already captured in `~/.local/state/scry/documents/` (`pdftotext -raw`, text layer). Added: its row to this package's `pkg/knowledge_index/datasheets.json`, copied with the same PDF and capture digests from the sibling `dx-g7-mpu401` package (the capture digest is verified by the tool on every quote). NEEDS-OCR: none. Not declared as programming model: §5.1's per-bit descriptions (564-694), left outside the official ranges rather than half-quoted; the OCR of §5.11 and §5.10 interleaves two columns, and the rows say so.

OLD ENTRY WRONG

The pre-pass named the whole `0x00..0x2F` range "Continue (MIDI 0xFC, val&3==1)", which is only one of the three MIDI cases and none of the play/record ones; it listed five sub-cases as five separate rows of the same key. The manual gives the range one format plus one table. The line numbers it gave all matched the source. Its DOSBox-X column also hid that the record half of that range is not implemented.

QUESTIONS

None blocked a row. One leniency worth naming: `cited._VALUE` treats a bare `return;` as a returned value, so an `agrees` can pass on a case whose only effect is falling out — no row here relies on it.

CALLEES

Ten decisions added, all `engine` (the MPU-401's own queue, timer and PIC machinery, which the dictionary does not cover): `MIDI_RawOutByte`, `QueueByte`, `ClrQueue`, `MPU401_Reset`, `MPU401_Event`, `MPU401_ResetDone`, `PIC_AddEvent`, `PIC_RemoveEvents`, `PIC_ActivateIRQ`, `PIC_DeActivateIRQ`. No existing decision changed.