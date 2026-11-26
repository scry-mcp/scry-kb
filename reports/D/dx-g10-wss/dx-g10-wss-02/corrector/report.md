**SLICE** dx-g10-wss-02 (wss:register:0x1C, 0x1D, 0x1E, 0x1F), dictionary `wss`. Files left in the slice folder: `corrector/corrections.tsv`, and `review-wss.txt` regenerated from the current dictionary.

**FIXED** 4

- `wss:register:0x1C` row 5 (vs `differs` on row 2): now an `absent` note. It cites the whole `default` case a write to I28 falls into (cs4231.cpp 593-595), where the byte is stored and nothing in that body sets a capture format from FMT1, FMT0 or C/L. The 196-197 and 624-625 quotes are gone: they showed playback taking its rate and format from 0x08, which is the I8 half row 2 itself states.
- `wss:register:0x1C` row 6 (vs `differs` on row 3): now an `absent` note over the same body 593-595, where the byte is stored and nothing in it makes the captured stream stereo or mono from S/M. The 594 and 487-489 quotes are gone: they only stored and read back.
- `wss:register:0x1E` row 4 (vs `differs` on row 2): now an `absent` note over 593-595, where the byte is stored and nothing forms a capture base from CUB7-CUB0. Row 3's read-back stays closed by its two `agrees` places.
- `wss:register:0x1F` row 4 (vs `differs` on row 2): same, with CLB7-CLB0.

**KEPT** 0.

**CHECK** `wss`: `rows check --partial` exit 0; `rows check` exit 0 (TOTAL entries 29, items 1126, open 0, faults 0).

**ALSO CHANGED** `wss:register:0x1C` gained a `structure` closure over 487-489. No reader refuted it: with rows 5 and 6 no longer `differs`, nothing claimed the read branch, and `rows check` reported it OPEN (487 branch, 488 store). The datasheet gives I28 no read row, so the read path is closed as structure, the form 0x0B and 0x1B already use for the same lines. Second sweep over the slice's other verdicts with the reader's complaint in mind: 0x1C row 7 (whether MCE is set), 0x1D row 4 (the read returns the stored byte) and the three `agrees` places on row 3 of 0x1D/0x1E/0x1F stand, each sentence shown by its cited lines.

**QUESTIONS** None.