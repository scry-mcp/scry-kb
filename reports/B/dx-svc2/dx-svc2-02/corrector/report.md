SLICE: dx-svc2-02 (dictionary `int33`, 28 entries, 0x1C to 0x35, 0x4D and 0x6D)

FIXED: 21. Every line of `reader.tsv` that was not `ok` is fixed; `corrections.tsv` has one line for each. The fixes were:
- **`over`, function not shown** (1D 7, 21 8-11, 23 5, 25 18, 26 8, 27 8, 2A 9 and 10): I added quotes of the function header and its closing brace, so the lines bracket the quoted store.
- **`over`, "keeps the value it held on entry"** (1F 8, 20 6, 21 7): I dropped the entry-value claim. The sentences are now negations ("AX is not stored in this case") over the whole case body.
- **`over`, readings** (21 11): the sentence now names the stores (`mouse.sub_mask`, `mouse.in_UIR`), not what they mean.
- **`vs`** (1F 11, 26 9, 31 9):
  - 1F 11 is now `extra`.
  - 26 9 is now `place`, because official lines 5764-5765 speak of the maxima.
  - 31 9 now states the one difference the lines show: when a video mode above 0x13 is set, the minimums and maximums are left as they were.
- **`agrees-no`**:
  - 1D 4: the doc row now says the stored page is the page the cursor will be displayed on, and the verdict stays on the store.
  - 27 2 and 3: I split each doc row in two. The mask half keeps its `agrees`. The 7.02+ scan-line half is a new doc row (9, 10) with a new `differs` note (11, 12) over the whole case 2082-2087.
  - 31 6: the check refuses a verdict over the stores at 1725-1726 and 1794-1795 (state lines, no effect). Row 6 is now `on: is` with no verdict, and the parent closures to 0x07 and 0x08 keep those stores.

KEPT: 0. I found no reader complaint to refute.

CHECK: `rows check --partial` on `int33.json`: exit 0, 56 entries, 1210 items, 0 open, 0 faults (command output, not read from a file).

ALSO CHANGED: only the new rows 9 to 12 of 0x27, which come from the split. I did not change the callee table. I changed no entries outside this slice; I compared the old and new dictionary entry by entry.

I regenerated `review-int33.txt` in the slice folder (rc 0, 56 entries, empty stderr). `corrections.tsv` is in the `corrector` folder.

QUESTIONS:
- The reader's aside on 0x27 row 3 is not addressed: no line names `textXorMask` as the "cursor mask". The `agrees` rests on the naming in the 0x0A entry. The tool does not let me cite those lines here, so a reader may flag it again.
- Other slices have the same "Mouse_Reset sets ..." single-line quotes (0x03, 0x05, 0x06, 0x0B). The reader passed them, but they have the same shape as the 0x21 rows it flagged. I left them alone.