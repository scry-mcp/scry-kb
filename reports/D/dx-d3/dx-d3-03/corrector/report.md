SLICE
dx-d3-03, dictionary `bda`, keys 0040:0088 through 0040:00B9. Reader verdicts: 235 ok, 4 over.

FIXED (4)
1. `ibm-pc:memory:0040:0093` row 2. The reader was right: line 1050 says "(see #M0030)", not "as at 0040h:0092h". Rewrote the sentence to "Bits 7-3 see #M0030; 2 multiple data rate capability determined, 1 multiple data rate capability, 0 =1 if 80 tracks." The existing quote 1050-1053 already carries it.
2. `ibm-pc:memory:0040:0098` row 3. The reader was right: the quote was a bare `case 0x86` and never showed the case belongs to INT 15 handled on AH. Added quotes for bios.cpp 6652 (`static Bitu INT15_Handler`) and 6705 (`switch (reg_ah)`) beside 6805-6814 and bios.h 166, so "INT 15/AH=86h" is in the lines rather than the writer's inference.
3. `ibm-pc:memory:0040:00A8` row 20. The reader was right: line 1235 is "Mode 11h" with no line count and no display type, so the sentence gave it a pairing the lines do not. Rewrote it: "The elements cover modes 00h-06h and 13h, each in 200-line mode for digital and 400-line mode for analog displays; mode 11h is listed without either."
4. `ibm-pc:memory:0040:00B5` row 1. The reader was right: 1335-1336 have "Dell 4xxDE" and Size BYTE but not the word "flags", which is line 1338. Widened the quote to 1335-1338 and trimmed the layout closure 1338-1339 to 1339 so line 1338 is claimed once.

KEPT (0)
None.

CHECK
- `bda`: `rows check --partial` exit 0 (TOTAL entries 90, items 1135, open 0, faults 0). The two new quote digests and the widened one were written by `rows quote --stamp`, not typed.

ALSO CHANGED
None. The second pass looked at every negation of the slice (all 30 entries, 142 rows): the slice has no `agrees` and no `unfollowed` closures to re-read, and the negations it does have ("never reads it back", "11 bytes reserved", "purpose the list does not give", "marks as a guess") are doc rows whose quoted lines carry the negation, which the reader had already judged ok. No row the reader did not refute was rewritten.

QUESTIONS
None.

Files left in the slice folder: `corrections.tsv` (the four verdicts, all fixed, with how) and `review-bda.txt` regenerated from the corrected dictionary.