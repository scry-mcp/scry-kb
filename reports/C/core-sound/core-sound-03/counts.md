# core-sound-03 counts

Entries written: 18 of 18. Each listed key has an entry: `sn76496` (0x00 to 0x07),
`saa1099` (the ranged keys 0x00..0x05, 0x08..0x0D, 0x10..0x12, 0x14, 0x15, 0x16, 0x18..0x19,
0x1C), `sn76496-device` and `saa1099-device`. A key of the list that its dictionary holds inside
a ranged entry counts as written.

Rows by party (92 rows in all):

- doc rows: 86.
- mame: 2 `differs` notes, 1 `extra` note, 18 `agrees` closures.
- dosbox-x: 2 `differs` notes, 1 `extra` note, 19 `agrees` closures.

Verdicts by class: `agrees` 37 (MAME 18, DOSBox-X 19), `differs` 4, `extra` 2, `absent` 0.

Callees added (8, none changed):

- `dosbox-x:logerror` = none:log
- `mame:set_ready_state` = writes
- `mame:freq` = none:accessor
- `dosbox-x:update` = engine
- `mame:describe_context` = none:accessor
- `dosbox-x:describe_context` = none:accessor
- `mame:from_hz` = engine
- `mame:clock` = none:accessor

Documents: both captures were already in the lane's document table (`SAA1099.raw.txt`,
`SN76494.raw.txt`, text `ocr`, `ocrmypdf + pdftotext -raw`). No document was added and none is
missing; no NEEDS-OCR.
