SLICE mame-snd3-07 (lane mame-snd3; 16 listed entries of `ym2612`, read by the reader together with the 3 entries of earlier slices: 29 in the dictionary).

FIXED 2

- `ym2612:register:0x80..0x8F` row 101 (reader: `over`). The sentence names both the four-bit field and the 15-to-31 expansion, and only the expansion sat in the quote. Widened `mame:.../ymfm_opn.cpp` 333-335 to 332-335, where line 332 is the comment "4-bit sustain level, but 15 means 31 so effectively 5 bits"; the region widened with it. Digest restamped by the tool (sha `7b50b5cc…`).
- `ym2612:register:0xB4..0xB7` row 102 (reader: `over`). The `[7, 3, 1, 0]` amounts were quoted (256-258) but the shift itself was not. Added the quote `mame:.../ymfm_opn.cpp` 265-267, whose line 267 is `return (m_lfo_am << 1) >> am_shift;`, and the region for it. The other quote of the row, 360-368, already showed that PM depth 0 leaves the phase alone. Digest restamped (`bb540496…`).

KEPT 0 (no line to show the reader wrong).

CHECK

- `ym2612`: `rows check --partial` exit 0 (TOTAL entries 29, items 674, open 0, faults 0). `rows review` exit 0, written to the slice folder as `review-ym2612.txt`.

ALSO CHANGED: none. I re-read every other `agrees` closure and every mame note of the slice's entries for the same slip (a sentence carrying a detail whose line is outside its quote): the D7/D6 pan bits, the DAC data/enable/test wiring, the algorithm table, the operator and channel offsets of the `0x1xx` bank, the `$A3/$A7/$AB/$AF` early return, the mode-register scheduling and the `else` that sends other registers to the FM engine all rest on lines inside their quotes. The writer's counts, times and check files are untouched.

QUESTIONS: none.