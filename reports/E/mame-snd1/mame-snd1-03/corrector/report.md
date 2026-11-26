SLICE: mame-snd1-03

FIXED: 8. The reader's 7 `over` and 1 `agrees-no` were all right, and I fixed each by widening the quote or trimming the sentence.
- `ym3526-device`, `chip:device:ym3526`, row 102: the quotes are now the whole bodies of `write_address` (798-806) and `write_data` (814-822), plus `ymfm.h` 548-552 for the unit "in clocks".
- `ym3526-device`, `chip:device:ym3526`, row 103: added the quote of `ymfm_opl.h` 129 (`REG_MODE = 0x04`).
- `ym3526`, `0x01`, row 101: added `ymfm_opl.h` 116-118 (`IsOpl2`, `IsOpl3Plus`).
- `ym3526`, `0x02`, row 101, and `0x03`, row 101: added `ymfm.h` 546 (`duration_in_clocks`).
- `ym3526`, `0x04`, row 102: the quote 1405-1408 is now 1402-1408, so it includes the comment "ensure ordering with timers".
- `ym3526`, `0xA0..0xA8`, row 101: split into two rows, because the old sentence went over the 30-word limit once widened.
  - 101 says only what `ymfm_opl.h` 225 and the layout comment at `ymfm_opl.cpp` 290-294 show.
  - The new 102 says the phase step starts from the low 10 bits times 4 (line 354).
- `ym3526`, `0xA0..0xA8`, `agrees mame 2`: I rebuilt the closure on lines 203, 225 and 354-365 and dropped 368, which never showed the F-number.

KEPT: 0. One partial case: for `0x01` row 101 the reader said line 246 was cut before the `: 0` arm. The line is whole in the file and `rows quote` prints it in full, ending `: 0; }`. The review text cuts it at about 110 characters, so the reader saw it truncated. I still widened the row with 116-118, which was the other gap the reader named.

CHECK: `rows check --partial` exits 0 for `ym3526` and for `ym3526-device`.

ALSO CHANGED: none that no reader flagged. I rechecked the other `agrees`, `unfollowed` and negations for the two slips seen here (a unit or fact outside the quoted lines, and a closure that cites only the store or accessor). I found no other case. Row 0xB0 `agrees mame 2` cites 364-365 and 368, which do show the block shift.

QUESTIONS: none.

I edited only `ym3526.json` and `ym3526-device.json`. `callees.json` is untouched. The slice folder has `review-ym3526.txt` and `review-ym3526-device.txt`, regenerated. `corrector/` has `corrections.tsv` and the check outputs (`check-ym3526-partial.txt`, `check-ym3526-device-partial.txt`).