SLICE
dx-g7-mpu401-cmd-01, dictionary `mpu401-commands` (kind `command`, the Roland MPU-401 command port), DOSBox-X as emulator.

FIXED
19 reader-refuted lines, all fixed:

- `0x3F` 1 (over): quote widened 813-815 to 813-816 so line 816 carries `$3F`.
- `0x8E` 1, 2 (over): number-column line 963 (`$8E`) quoted beside 990, declared official and added as the entry's region.
- `0x8F` 1 (over): line 964 (`$8F`) quoted and declared the same way.
- `0x8F` agrees dosbox-x 2 (agrees-no): closure `agrees` added over mpu401.cpp 560-570, the `if (mpu.state.playing)` gate that decrements the conductor counter and calls `UpdateConductor`; the PLAY-mode half is now cited.
- `0x94` 1, 2 (over): line 1020 (`$94`) quoted beside 1035 and declared.
- `0x95` 1 (over): line 1021 (`$95`) quoted beside 1036 and declared.
- `0xA0..0xA7` 2 (over): sentence trimmed to what 1074-1075 say; "send ... back" belongs to 1070-1073, which the dictionary closes `see-also`.
- `0xAB` 2 (over): sentence trimmed to what 1076 says.
- `0xAC` agrees dosbox-x 2 (agrees-no): agrees kept, `extra` note added quoting 236-239 (ACK queued before the version byte).
- `0xAD` agrees dosbox-x 2 (agrees-no): same, `extra` note over 240-243.
- `0xAF` agrees dosbox-x 2 (agrees-no): same, `extra` note over 244-247.
- `0xB9` 2 (over): quote widened 1108-1112 to 1107-1112 so `$B9` is carried.
- `0xD0..0xD7` agrees dosbox-x 2 (agrees-no): region 374-403 added with five `agrees` closures (374-381, 382-386, 387-391, 392-397, 398-403) showing the length per status byte and the bytes sent.
- `0xDF` 2 (over): quote widened 1180-1185 to 1174-1185 so `$DF` is carried.
- `0xDF` agrees dosbox-x 2 (agrees-no): region 404-421 added with three `agrees` closures (404-405, 406-417, 418-421) showing the message sent and ended on EOX.
- `0xE0..0xEF` 1 (over): quote widened to 1191-1196 (carries `$E0`) plus 1290-1291 for `$EF`.
- `0xE0..0xEF` 7 (over): quote widened 1253-1254 to 1247-1254 so `$E7` is carried.

KEPT
0.

CHECK
`mpu401-commands`: `rows check --partial` rc=0 (19 entries, 535 items, open 0, faults 0; official lines 251, none unowned). The full check without `--partial` is also rc=0.

ALSO CHANGED
Two rows no reader refuted, the same slip the reader flagged elsewhere (a sentence naming a command its quote does not carry): `0xAF` row 2 widened 1085 to 1084-1085, and `0xB1` row 2 widened 1092-1093 to 1091-1093. Both appear in `corrections.tsv` with verdict `(none: same slip)`.

QUESTIONS
None. One observation rather than a question: the capture renders `$B1` and `$E1` as `$Bl` and `$El` (lowercase l for 1). `0xB1` row 1 and `0xE0..0xEF` row 3 say so in effect only through the quoted lines; the reader accepted both, so they stand.