**SLICE** dx-d2-03 (dictionary `vectors`, entries 0x2C-0x3F)

**FIXED** 1
- `ibm-pc:vector:0x30` row 4 (`place`): the reader was right that "at DOS startup" was not in the cited 4844-4848. Added `dosbox-x:src/dos/dos.cpp 4401` (the `DOS(Section*):ModuleBase` constructor line, the one the reader named as where the claim is true) as a quote beside 4844-4848, stamped its digest with `rows quote --stamp`. The sentence was not trimmed, because the issue is a missing anchor and not a false statement, and the same construction (enclosing function's opening line quoted beside the body lines) is how the reader already accepted 0x31 row 2, which quotes the destructor's line 5131 against 5176-5177.

**KEPT** 0

**CHECK** `vectors` — `rows check --partial` exit 0 (all 64 entries, 0 open, 0 faults).

**ALSO CHANGED** none. Second pass over the slice's other `agrees`, negations and non-`doc` rows, with the same slip in mind: 0x2C rows 2-3 and their two `agrees` closures, 0x2D row 3 ("instead of leaving it at an IRET", contrasted against the named doc row 2), 0x2E rows 2/3/5/6 and their three `agrees` closures (the whole handler body 1874-1907 quoted in three parts), 0x2F row 6, 0x31 rows 1-2, 0x32 rows 3-4, 0x33 rows 5-6 (the `Mouse_Drv` branch with its fall-through `break` quoted whole for "leaves both as they were"), 0x34-0x3F place notes — each sentence verified against its quoted lines; no change made.

**QUESTIONS** none.

Files left: `corrector/corrections.tsv`; `dx-d2-03/review-vectors.txt` regenerated (135514 bytes) from the corrected dictionary.