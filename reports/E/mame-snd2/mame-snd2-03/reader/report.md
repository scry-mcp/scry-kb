SLICE mame-snd2-03 (dictionary ym2203). Rows read: 59. Closures read: 11, all `agrees`; there were no `unfollowed` closures. I also glanced at the `structure` closures, which were fine.

Verdicts over the 70 lines in `reader.tsv` (59 rows plus 11 `agrees`):

| Verdict | Count |
|---|---|
| ok | 63 |
| over | 6 |
| vs | 1 |
| wrong, party, agrees-no, unfollowed-no, unreadable | 0 |

Lines that are not `ok`:

- `ym2203:register:0x80..0x8F`, row 2: **over**. "The capture reads the last address $SE" is on datasheet line 221, which this row does not quote. It quotes only 268-269 and 302. (true around: `datasheet:YM2203.raw.txt:221`)
- `ym2203:register:0xA0..0xA3`, row 4: **over**. "bits 5 to 0 of 0xA4 above all 8 bits of 0xA0" needs the MSB-first definition of `word()`. The quoted line `ymfm_opn.h:209` only lists the arguments. (true around: `ymfm_opn.h:241-245`)
- `ym2203:register:0xA4..0xA7`, row 3: **over**. "The six high bits" has the same gap. (true around: `ymfm_opn.h:241-245`)
- `ym2203:register:0xA8..0xAB`, row 5: **over**. "8 bits of 0xA8 plus n below bits 5 to 0 of 0xAC plus n" has the same gap. (true around: `ymfm_opn.h:241-245`)
- `ym2203:register:0xAC..0xAF`, row 3: **over**. It is the same sentence as the previous row, with the same gap. (true around: `ymfm_opn.h:241-245`)
- `ym2203:register:0xB0..0xB3`, row 5: **over**. The quoted lines `ymfm_opn.h:145-146` (`if (!IsOpnA) return chnum;`) show neither the base 0xB0 nor that the value is the channel offset. 0xB0 is on 210-211, which this row does not quote. (true around: `ymfm_opn.h:141-146` and `210-211`)
- `ym2203:register:0xA8..0xAB`, row 4: **vs**. The sentence is right (`ymfm_opn.h:199`, `ymfm_opn.cpp:285-295`), but it states no difference from row 1. The document gives the F-numbers of three channels or slots in special mode. MAME gives three operators of channel 2 the three frequencies. That reads as an `agrees` or a `place`, not a `differs`.

Observation, not a verdict: the "WRITE DATA table (heading at 0x21)" in every row 2 points to another entry for the table heading. The quoted lines do not show the table. I read it as a cross-reference and marked those rows `ok`.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd2/mame-snd2-03/reader/`: `reader.tsv` and `times.tsv`.