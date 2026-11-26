**SLICE dx-g10-innova-02** (innova: `innova:register:0x1C` and the covering entry `innova:register:0x1D..0x1F`, which holds the merged keys 0x1D, 0x1E and 0x1F).

- **Rows read:** 13 (8 in `0x1C`, 5 in `0x1D..0x1F`).
- **Closures read:** 1 (`agrees dosbox-x` on row 3 of `0x1C`).
- **Verdicts:** 14 `ok` (13 rows + 1 closure); 0 `over`, 0 `wrong`, 0 `vs`, 0 `party`, 0 `agrees-no`, 0 `unfollowed-no`, 0 `unreadable`.

**Every line that is not `ok`:** none.

Note: `reader-entries.tsv` was absent from the slice folder. I took the entry list from `entries.tsv` and the merge in `merged.tsv`, and judged the dictionary's covering entry for 0x1D-0x1F. Every quoted line was checked at its pin in the DOSBox-X checkout and in the MOS6581 capture; the cited regions match. Output written to `reader/reader.tsv` and `reader/times.tsv`; nothing else touched.