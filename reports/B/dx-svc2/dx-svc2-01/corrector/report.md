SLICE: dx-svc2-01 (dictionary `int33`, 28 entries, `0x33/0x00/0x00` to `0x1B`)

FIXED: 19 of 19 reader lines. All 19 are in `corrections.tsv`.
- Rows the reader said were `extra` but whose subject the official lines speak of became `differs`. This covers the NEC and wheel departures in 0x03, 0x05, 0x06, 0x07, 0x08, 0x09, 0x10, 0x12 and 0x13.
- In 0x00 row 10 and 0x18 row 14 the sentence was wrong. AX keeps its entry value (0000h and 0018h), so they are now `differs` rows that say so.
- 0x04 row 9: "rounded" is gone, because `POS_X` is a masking macro outside the cited lines.
- 0x07 and 0x08 row 10 now carry the `assume_max_x == 0` and `assume_max_y == 0` conditions.
- 0x0A got an `extra` row 11 for the unconditional mask stores, which answers both `agrees-no` lines there.
- 0x13 row 5's sentence now says the stored threshold is the speed above which motion is doubled. The reader is right that nothing in the code doubles motion, and I cannot show that with lines inside the entry.

KEPT: 0 (no reader line was refuted).

CHECK: `rows check --partial` on `int33`: exit 0 (entries 28, items 655, open 0, faults 0).
- A first run was red (open 2, faults 2). It went green after I added the NEC `if` line to the quotes of 0x05 and 0x06.
- The regenerated `review-int33.txt` is in the slice's folder.
- `callees.json` is unchanged.

ALSO CHANGED (no reader had refuted these; all follow from the "one class per row" rule):
- Where a note became `differs` on a row that already had an `agrees`, I removed that `agrees` closure and put its lines into the note, with the agreeing half in the sentence.
- 0x05 and 0x06: closures on rows 3 to 6, 4 each.
- 0x07 and 0x08: row 2, 1 each.
- 0x09: row 5.
- 0x10: rows 2 to 4.
- 0x13: rows 2 and 3.
- New rows beyond the reader's lines:
  - 0x03 row 11: extra for the NEC AX value.
  - 0x05 and 0x06 rows 13 and 14: differs on rows 5 and 6 (CX and DX).
  - 0x07 and 0x08 row 12: extra for the NEC button data.
  - 0x10 rows 9 and 10: differs on rows 3 and 4.
  - 0x12 row 14: differs on row 3.
  - 0x13 rows 8 and 9: differs on row 3 and extra for the NEC BX value.

QUESTIONS:
- 0x07 and 0x08 rows 3 and 4 and 0x13 rows 4 and 5 keep their `agrees` closures, although the NEC branch ignores CX and DX there. The reader did not flag them. Making them `differs` would be the same merge as above; I left them as they were.
- 0x11 row 7 (NEC, "instead") and the `extra` rows in 0x0F row 7 and 0x1A row 10 say a store happens only under a condition. Official rows speak of the same registers. The reader accepted them and I did not touch them.