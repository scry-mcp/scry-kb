SLICE: mame-snd2-03 (dictionary `ym2203`, 11 entries, 0x40..0x4F through 0xB0..0xB3)

FIXED (7): all 7 lines the reader did not mark `ok`. Each is in `corrector/corrections.tsv`.
- 0x80..0x8F row 2: dropped the "$SE" clause, because that text is on line 221, which only row 1 quotes. The row now says only what lines 268-269 and 302 show.
- 0xA0..0xA3 row 4, 0xA4..0xA7 row 3, 0xA8..0xAB row 5 and 0xAC..0xAF row 3: added `ymfm_opn.h:241-244` to the quote (`word()` lists the high bits first and shifts them). "Above" and "below" now read "shifted above", and I added the lines to each entry's regions. In the two special-mode rows I shortened the sentence to 28 words, since the first rewrite was 31 and the check refused it.
- 0xB0..0xB3 row 5: the quote is now `ymfm_opn.h:142-146` (`channel_offset`) plus `210-211` (the 0xB0 base). The sentence says the offset is n when the chip is not an OPNA. I widened the region from 145-146 to 142-146.
- 0xA8..0xAB row 4: the reader was right, it states no difference from row 1. Row 1 is now closed `agrees` over `ymfm_opn.cpp:285-295`, `ymfm_opn.h:199` and `ymfm_opn.h:206`. Row 4 stays as a `place` note (`on: place`, `vs: place`, no `row`).

KEPT (0): none.

CHECK:
- `ym2203`, `rows check --partial`: exit 0 (29 entries, 630 items, open 0, faults 0).
- `ym2203`, `rows check` without `--partial`: exit 0.

Other entries and the second look: I re-read the other doc rows, `agrees` and negations of the slice for rows that state something on lines they do not quote, and found none. `review-ym2203.txt` is regenerated for the whole dictionary. The dictionary is rewritten in the writer's format (JSON, indent 1) and the digests are stamped. `callees.json` is untouched.

ALSO CHANGED: nothing the reader did not name, apart from the 0xA8..0xAB row 1 verdict change described above.

QUESTIONS: one. The datasheet says "three channels" for 0xA8..0xAE, while MAME gives three operators of channel 2 the three frequencies. I closed row 1 as `agrees` as the reader suggested. The `place` note states what MAME actually does, so the gap stays visible there.