SLICE: dx-g10-pas-01 (lane dx-g10-pas, dictionary `pas`), corrector over the 28 entries of `entries.tsv`.

FIXED: 8

- `pas:register:0x801` row 10 (wrong): the document says "Reset this bit by acknowledging the interrupt"; the sentence had it backwards. Now "reset by acknowledging it".
- `pas:register:0x801` row B (over): line 810 gates the unmute clear on `orig`; now says so.
- `pas:register:0x801` row D (over): quotes widened to 606-610 and 614-621, so the condition (status bits 4-3 for output, bit 2 for input) is cited; sentence rewritten to those bits.
- `pas:register:0x801` row E (vs): neither 647 nor 715 reports D6, so no departure from row 4; the note is now `extra` on its own subject.
- `pas:register:0xC02` row 11 (over): sentence trimmed to the five items its lines carry; quotes now 1911-1913 plus 1914-1924, 1925-1933, 1935-1943, 1944-1950 for D7, D6, D5 and D4 (the four mixer connections cannot be quoted whole within six places).
- `pas:register:0xC02` row B (over): added 368-370 and 471-473; the sentence now states D6 needs the filter gate and timer mode.
- `pas:register:0x1400` row A (over): quotes widened to the whole second write switch (858-890, 891-927); the entry gained 858-927 as a section region with a `structure` closure so the `absent` note cites one whole body, inside the tool's 60-line limit. The sentence names the arms that exist and the one 0x1400 lacks, for the Plus and 16 (not "MV101", which no cited line names).
- `pas:register:0x1400` row C (over): added 616-621 (bits 3-1 from the timer) and 655-662 (bits 7-5 from register 0) to 627, and the sentence now places each group of vector bits.

KEPT: 0.

CHECK: `pas` rc=0 (`TOTAL entries 28, items 1024, open 0, faults 0`), recorded in `corrector/check-pas.txt`.

ALSO CHANGED: no row the reader judged `ok` was altered. The only structure added is the 858-927 section region and its `structure` closure on `pas:register:0x1400`, both in service of that entry's fixed note. `review-pas.txt` regenerated in the slice folder (28 entries); `corrector/corrections.tsv` written. The second pass over the remaining `agrees` verdicts, `unfollowed` closures (none in this slice) and negations found the same slip nowhere else: each `absent`/negation cites a whole case or function body, and the four `agrees` (0x802 row 7, 0xC02 row 12, 0x803 row 9, 0x1000 row 3) cite the store or reload that does what their row says.

QUESTIONS: none.