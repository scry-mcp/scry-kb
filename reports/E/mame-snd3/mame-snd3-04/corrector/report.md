SLICE: mame-snd3-04 (lane mame-snd3, dictionary ym2610, emulator mame)

FIXED: 5 (every non-`ok` line of `reader.tsv`; the reader was right each time)
- `0x18`, note 102 (over): the sentence said "START", a name no cited line shows. It now says MAME's execute flag, bit 7 of ADPCM-B register 0. I added `ymfm_adpcm.h:272-274` to the quote, which shows execute, record and external.
- `0x1C`, `agrees` mame 3 (agrees-no): I added `ymfm_opn.cpp:2174` and `2181-2183` to the closure, beside the 0xbf mask. Together they show D7 as ADPCM-B, D5-D0 as ADPCM-A, and D6 left unmasked.
- `0x1C`, `agrees` mame 4 (agrees-no): the closure was narrowed from `2028-2031` to `2028` (plus the read mask at `1942`), which is all row 4 says. The clearing in `2029-2031` is now an `extra` note (row 101) quoting those lines.
- `0x14..0x15`, `agrees` mame 4 (agrees-no): I added `ymfm_adpcm.cpp:691-693` (address >> shift compared with `end()`, returns true). I also added the shift chain `391` and `847`, which carry the 8 from `ymfm_opn.cpp:1854` to the `658-659` return. Now the lines show `end()` as address bits 23-8.
- `0x14..0x15`, note 101 (over): the sentence was rewritten to what the lines show. When the low 8 bits are all 1, it reports the end as hit if the address >> 8 equals `end()`. I dropped "stops" (the cited body only returns true). The "8" now rests on the quoted chain.

KEPT: 0. Nothing the reader judged wrong was refuted.

CHECK:
- ym2610 `rows check --partial` on the live dictionary: exit 0 (28 entries, 575 items, open 0, faults 0).
- I also ran the check on a copy before applying, and the live file came out byte-identical to the checked copy.

ALSO CHANGED:
- `0x12..0x13`, row 4 `agrees`: I added `ymfm_adpcm.cpp:391` and `847` to the closure, plus matching regions. It rested on `ymfm_opn.cpp:1854` alone for the shift of 8, which is the same slip the reader found in `0x14..0x15`. The reader had marked it `ok`.
- The other `agrees` and negations of the slice's entries I re-read for the same slips, and found no more. The one I left unchanged is the `IsOpnA ? ... : 0` accessors (`0x22` row 3, `0x60..0x6F` rows 3 and 5). No cited line shows the YM2610 instantiates with `IsOpnA` true. The reader marked them `ok`, and I did not change them.
- No change to `callees.json`.

QUESTIONS: none.

Files are in `corrector/`: `corrections.tsv`, `apply_edits.py` (the edits, with count assertions) and `work/` (copies from before and after). `review-ym2610.txt` is regenerated in the slice folder.