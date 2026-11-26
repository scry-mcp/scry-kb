**SLICE**: dx-svc1-02 (lane dx-svc1, dictionary int2f, 28 entries).

**FIXED**: 38. These are all the non-`ok` lines of `reader.tsv`: 22 `over`, 5 `vs`, 4 `agrees-no` and 7 `unfollowed-no`. Each one is in `corrections.tsv`.
- **Wording trimmed:** 4A/11 row 16, B8/00 rows 4 and 5, and the "MSCDEX 2.00" wording in 15/0B, 15/0D and 15/0E row 1.
- **Quotes widened:**
  - 15/02, 15/03 and 15/04 row 8, so the sentence is only what line 1500 shows.
  - The `dos_inc.h` constants 446, 456, 461 and 466 are now quoted where rows state the values 1, 11, 15 and 21.
  - 15/05 rows 1, 11 and 12, and 15/0E rows 3 to 6.
- **Class changed:** 4A/01 row 7 went from `extra` to `differs` on row 1. 43/00 row 7 went from `absent` to `differs` on row 3.
- **B8/00:**
  - Row 10 (note) removed.
  - Row 5 is now an `agrees` on the store at line 872.
  - The row 2 closure is lines 869-870, without `nothing`.
- **Closures rebuilt:**
  - 4A/33 row 2 now cites 952-954.
  - 15/0E row 4 now cites 1545-1547.
  - 15/0E row 9 now cites the two `DOSERR_*` constants, which I added as regions of the entry (a bare `#define` cannot be an `agrees` otherwise).
- **`unfollowed` turned into `agrees`:** all the `CALLBACK_SCF` ones (7 the reader listed, plus the same pattern at the 15/08 row 7 call and at 15/0E rows 8 and 10).

**KEPT**: 0. The reader was right on every line. Two partial points are in the notes below.
- **4A/33 row 14:** the reader was right that "passing the call on" is not in lines 951-958. I kept the sentence and quoted `INT2F_Handler` 99-101, which shows it.
- **15/03 and 15/04 row 9:** I kept `differs` and added the lines that show the broader failure condition, as 15/02 already had.

**CHECK**: `rows check --partial` on `int2f` ends at exit 0 (56 entries, 0 open, 0 faults). Captured in `final-check.txt`. No entry outside the 28 changed (compared against a copy taken before the edit).

**ALSO CHANGED** (no reader refuted these):
- `callees.json`: `dosbox-x:CALLBACK_SCF` went from `shared:ibm-pc:call:0x21` to `writes`. `docs/new-emulator.md` names it as a writing helper, and the tool refused any `agrees` through it otherwise. I flipped it on a copy first: only entries of this slice (15/xx) changed state, and no other dictionary entry was affected. This is a change of an existing decision, as the writer rules require me to say.
- 15/01 and 15/0D: new `extra` row 7, "the handler clears CF on entry" (line 1487). With `writes`, that call became an open item in both.
- 15/0C row 1: same "in MSCDEX 2.00 and later" wording slip as the reader flagged elsewhere; the line says "CD-ROM v2.00+".

**QUESTIONS**:
- The reader left the `absent` notes of 4A/10, 4A/11, 4A/16, 4A/17 and 4A/18 as `ok`, but raised whether the "Unhandled ..." debug log counts as a logged refusal (then they would be `differs`). I kept them `absent`, because the guest cannot see a log. The rule text ("a logged refusal ... makes the note `differs`") does not say whether it means a guest-visible one. The owner should decide.
- Slice 03 and the int31 dictionary share `callees.json`. If they use `CALLBACK_SCF`, they now meet it as `writes`.

The regenerated `review-int2f.txt` is in the slice folder, `corrections.tsv` is in `corrector/`, and the scripts and copies I used (`fix.py`, `*.before.json`, `exp1/`) are also in `corrector/`.