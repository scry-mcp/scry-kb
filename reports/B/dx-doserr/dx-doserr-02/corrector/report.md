SLICE: dx-doserr-02 (lane dx-doserr, dictionary dos-errors)

FIXED: 0. All 97 reader lines are `ok` (`awk` count of non-`ok` lines: 0), so there was nothing to correct.

KEPT: 0. The reader refuted no row, so there was none to defend.

CHECK:
- `dos-errors`, restricted to the 95 entries of the slice, `rows check --partial`: exit 0 (entries 95, items 257, open 0, faults 0).
- `dos-errors`, whole dictionary, `rows check --partial`: exit 0 (entries 195, items 488, open 0, faults 0).

ALSO CHANGED: nothing. I edited neither the dictionary nor the callee table.

What I did instead of correcting:
- **The "look again" pass.** The slice has no `agrees`, `unfollowed` or negation rows. I counted 97 `doc` rows, 5 `version` closures and 14 `elsewhere` closures, and no dosbox-x notes, so the same slip could not repeat there.
- **My own check of the rows.** The reader said it never saw its script flag a mismatch, so I ran a separate script over the 95 entries. For each `doc` row it read the quoted lines from the pinned list and compared the hex code, the decimal code, the quoted description and any "only/never/always". It flagged only entry 190, whose description wraps over source lines 8328-8329 and which the row quotes in full, so it is a false alarm. As a control, a sentence with invented words was flagged as expected.

Files written in the folder for my own files: `corrections.tsv` (header only, since there are no corrections), `check-dos-errors.txt` and `check-dos-errors-whole.txt`. I regenerated `review-dos-errors.txt` in the slice's folder (46391 bytes, `rows review` exit 0).

QUESTIONS: none.