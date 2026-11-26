SLICE: mame-snd2-01 (dictionaries `ymopm-device` and `ym2151`)

FIXED: 16, the reader's whole list. All 16 are in `corrector/corrections.tsv`.
- **Device, row 5 (status read):** I added the lines that set the timer A and timer B status bits to its `agrees`.
- **Device, row 16 (CT1/CT2 at reset):** the `unfollowed` was wrong. `ym2151::reset` only calls the engine reset and has no CT write, so it is now an `absent` note quoting the whole body (`ymfm_opm.cpp` 414-417).
- **`0x1B`, row 3 (CT at reset):** the same case, fixed the same way.
- **`0x08`, row 1 (key on):** I added the line that stores the per-slot key-on bit (`ymfm_fm.ipp` 521) as a region of the entry and as an `agrees`.
- **`0x20..0x27`, row 3 (FL):** I widened the quote to 151-153 so it includes the "SELF FEEDBACK LEVEL" heading, and dropped "of the operator". The `key` closure over line 151 had to go too.
- **11 rows that said "four operators":** the datasheet says "four data set one note" and never "operators". These are `0x40..0x5F` rows 1-3, `0x60..0x7F` row 1, `0x80..0x9F` rows 1 and 3, `0xA0..0xBF` row 1, `0xC0..0xDF` rows 1 and 3, and `0xE0..0xFF` rows 1 and 4. They now say "four of which set a note". I found no better quote that would carry "operators".

KEPT: 0.

CHECK (`rows check --partial`, run again after the last edit):
- `ymopm-device`: exit 0.
- `ym2151`: exit 0.

ALSO CHANGED: only `0xE0..0xFF` row 4 (DIL), which the reader did flag. My first rewrite was 32 words, over the 30-word limit, so I shortened it. I also added two `absent` note rows (device row 24, `0x1B` row 5), which replace the two `unfollowed` closures.

QUESTIONS: none.

I did not change the other doc rows that mention operators (`0x20..0x27` rows 1, 2 and 5). The lines say "OP: FM Operator" and "OP circuit", and the reader marked them `ok`. The same goes for the emulator `agrees` that cite an accessor in `ymfm_opm.h`. The `keyonoff` entry in `callees.json` stays `writes`, so the callee table is untouched.

Files are in `mame-snd2-01/`:
- `corrector/corrections.tsv`
- `corrector/check-ymopm-device.txt`
- `corrector/check-ym2151.txt`
- `review-ymopm-device.txt` (regenerated)
- `review-ym2151.txt` (regenerated)