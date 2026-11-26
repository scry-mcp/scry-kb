SLICE: `dx-g8-vother-01`, dictionary `vother` (28 entries: the CGA/MDA/Hercules control ports of DOSBox-X, emulator dosbox-x).

FIXED: 27 (every non-`ok` line of the reader's `reader.tsv`). Per line, in `corrector/corrections.tsv`; the chief ones: quotes widened to the line that shows the fact (e.g. 0x3B4 row 6 now cites 361-363 for the OR into the reads; 0x3B1/0x3B3/0x3B7 cite 72-76 for the index switch and 243-254 for the returns; 0x3B2/0x3B6 cite the loop 1409-1416 plus the single store at 58; 0x3DB cites `include/dosbox.h:237` for `IS_TANDY_ARCH`; 0x3DC cites the case bodies 386-396), the 0x3B4/0x3B5 verdicts rebuilt on the store and the switch, 0x3D9 row 3 trimmed to what 2239-2240 say, and 0x3DA (Tandy register index) made an official entry from the Tandy capture line 2242.

KEPT: 0.

CHECK: `vother` exit 0 (`rows check --partial`: 28 entries, 666 items, 0 open, 0 faults).

ALSO CHANGED (rows no reader refuted):
- `vother:register:0x3DA`: outside the refuted row, the entry gained the official region 2242 and two doc rows, the dictionary's `official` list gained 2242, its `source: emulator` and `searched` were removed, and its second emulator note was folded into the `agrees` on the new doc row 2. Forced by the reader's `vs` on row 1: the capture names the port one line past the old region.
- `vother:register:0x3D8`: the `agrees` on doc row 2 (lines 718-726) was removed. Row 6 became the `differs` note of row 2, and one row carries one verdict class; its quotes cite bit 2 at 731 and bit 0 at 752-753, which the reader asked for.
- `vother:register:0x3D9`: the `agrees` on row 2 now runs 653-664 instead of 653-663, so the `break` at 664 stayed claimed after row 4 was removed.

QUESTIONS: none about the check. Note, not a change: the same Tandy capture documents the Tandy side of 0x3DB, 0x3DC, 0x3DD, 0x3DE and 0x3DF at 2243-2290, outside the declared official region; the reader did not refute those notes, so those entries stay `source: emulator`.