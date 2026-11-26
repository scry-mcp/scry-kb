SLICE
dx-doserr-01 (lane dx-doserr, dictionary `dos-errors`)

FIXED (1)
- `dos-errors ibm-pc:error:65` row 2, verdict `over`. The reader was right. The sentence names the heading "OEM network errors (INT 24)", but its only quote (INTERRUP.G 8199-8200) held no heading line. I added a quote of line 8183, which is the heading line `---OEM network errors (INT 24)---` and was already in the entry's regions. The sentence is unchanged, and row 1 of the same entry already quotes 8183 the same way.

KEPT (0)
- No reader verdict was refuted. The reader gave 122 rows `ok`.

CHECK
- `dos-errors`: `rows check --partial` exit 0, `TOTAL entries 100, items 231, open 0, faults 0`.
- I ran it against the corrected file. `review-dos-errors.txt` was regenerated from it with `rows review` (exit 0), and entry 65 now shows the 8183 quote in row 2.

Second look at the rest of the slice
- There are no `agrees`, `unfollowed` or negations in these entries. The only closures are `version` and `see-also`, and the dosbox-x notes are all `place`.
- I checked the "Under the heading X" slip across the whole slice. I parsed `review-dos-errors.txt`: 97 rows carry that phrase, and each one quotes its own heading line. The 19 "DOS 2.0+" rows quote `---DOS 2.0+ ---`, with a trailing space in the source line.
- The 4 doc rows without the phrase (codes 80 to 83) name no heading, so they do not repeat the slip. I did not read the other 100 or so sentences beyond comparing code, text and heading against their quotes.

ALSO CHANGED
- None.

QUESTIONS
- None.

My first rewrite of `dos-errors.json` used `indent=None` and collapsed the file to one line. I restored it to the original `indent=1` layout, and a diff against the writer's copy (`work/dos-errors.json`) now shows only the added quote.

Files are in `corrector/`: `corrections.tsv`, plus the regenerated `review-dos-errors.txt` in the slice folder.