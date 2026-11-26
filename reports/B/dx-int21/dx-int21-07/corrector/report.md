SLICE: dx-int21-07 of lane dx-int21 — dictionary `int21`, 26 entries, emulator dosbox-x. `corrections.tsv` written to the corrector folder; `review-int21.txt` regenerated in the slice folder.

FIXED: 74

KEPT: 2
- `ibm-pc:call:0x21/0x71/0x4E`, agrees dosbox-x row 7. The cited `dos.cpp` 5659-5666 hold `dta.GetFindData(...,&c)` and `reg_cx=c`; the callee table gives `GetFindData` `writes`, so the call is the effect a verdict may cite, and the purpose "Unicode conversion flags" is the document's. The `*c` that carries the flags is `dos_classes.cpp` 597-600 (the reader's 604-606 are `GetSearchDrive`), and that line lies outside the entry's regions: a closure citing it holds no item and `rows check` refuses it.
- `ibm-pc:call:0x21/0x71/0x4F`, agrees dosbox-x row 5. Same case at `dos.cpp` 5691 (the call) and 5692 (`reg_cx=c`).

CHECK: int21, `rows check --partial` exit 0 (`TOTAL entries 194, items 17208, open 0, faults 0`).

ALSO CHANGED:
- `0x71/0x47` row 9: `on` changed from `in DL` to `does` (the reader wrote this in an otherwise `ok` line).
- `0x71/0x73/0x05` row 8: quote widened from 3398-3401 to 3396-3404 so the "only bit 0 of SI" negation cites the whole branch, the same slip the reader refuted elsewhere.
- `0x71/0x43` rows 3b and 3c: finding 104 forces a `differs` on row 3b and the verdict rule allows one class per row, so the build's refusal of the set halves (BL=3/5 and BL=7) is now the row's verdict, its agreeing half and the "does more" cases folded into notes 10b and 10c; the agrees closures on 3b/3c were removed, their lines now closed by the existing `structure`.
- Callee table untouched: no decision needed adding or changing.

QUESTIONS: none.