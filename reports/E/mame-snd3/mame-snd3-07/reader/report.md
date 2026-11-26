SLICE mame-snd3-07 (lane mame-snd3, 16 entries of ym2612, emulator mame)

Rows read: 55
Closures read: 6 (`agrees mame 1` in each of the six entries that carry doc rows)
Verdicts: ok 59, over 2

Written to `reader/reader.tsv` and `reader/times.tsv`. Every line not `ok`:

```
ym2612:register:0x80..0x8F  row 101  over
  Sentence: "MAME expands a cached sustain level of 15 to 31, so the four-bit field acts as five bits."
  Evidence: 15 to 31 is shown by ymfm_opn.cpp 333-335, but "four-bit field" rests on op_sustain_level's 4 bits (ymfm_opn.h 229)
  Fix: wider quote (true around: ymfm_opn.cpp 332)

ym2612:register:0xB4..0xB7  row 102  over
  Sentence: "MAME shifts the LFO value by 7, 3, 1 or 0 for AMS, and PM depth 0 leaves the phase unmodulated."
  Evidence: the am_shift amounts [7,3,1,0] are ymfm_opn.cpp 256-258, but the shift of the LFO value itself is line 267
  Fix: wider quote (true around: ymfm_opn.cpp 265-267)
```