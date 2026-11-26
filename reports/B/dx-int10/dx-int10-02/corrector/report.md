SLICE: dx-int10-02 (dictionary `int10`, 28 entries)

FIXED: 12. This is every line of `reader.tsv` that was not `ok`: 9 `over`, 1 `agrees-no`, 2 `vs`.
- **`over` (9):** the five "Mouse_AfterNewVideoMode after it" rows (0x11/0x10 row 17, 0x11/0x11 row 5, 0x11/0x12 row 4, 0x11/0x14 row 4, 0x11 row 2) now quote 312-313 and 461-462. The four place rows `Q` of 0x11/0x21 to 0x11/0x24 now quote the whole `graphics_chars` block at 373-381.
- **`agrees-no` (0x11/0x21 `agrees` row 4):** I kept the `agrees` and added an `extra` note, row 7, quoting 378-379. Any BL other than 0x00, 0x01 and 0x03 stores 24, as BL=0x02 does.
- **`vs`, 0x11/0x30 row 16 (Tseng BH above 7):**
  - It is now `differs` notes on row 9 (CX, row 16) and row 10 (DL, new row 18). I removed the old `agrees` closures on rows 9 and 10, so each row has one class.
  - Each sentence carries both halves: BH at most 0x07, and any BH on a Tseng ET4000.
- **`vs`, 0x11/0x30 closure `version` 3044-3047:**
  - It now covers only 3044-3045 (UltraVision).
  - Lines 3046-3047, the BUG note on the IBM EGA about DL, are a new `doc` row 17 (`out DL`).
  - Its `differs` note is row 19, quoting 453-456 and 375-376: on an EGA machine DL is the rows byte, as on any machine, and AX=1121h stores that byte as one less than the row count.

KEPT: 0. The reader was right in every case.

CHECK:
- `int10`: `rows check --partial` exit 0 (56 entries, 2440 items, open 0, faults 0).
- I diffed the dictionary against the copy taken before the edits. Only entries of this slice changed, and the callee table was not touched.

ALSO CHANGED (rows no reader refuted):
- **0x11/0x22 (new row 5), 0x11/0x23 (new row 5), 0x11/0x24 (new row 7):** each gets the same `extra` note on the `default` arm of `graphics_chars`. Their `agrees` over 374-380 hid it, as in 0x11/0x21, and the same slip was likely to be flagged there next.
- **0x11/0x30:** rows 17, 18 and 19 and the removal of two `agrees` closures follow from the reader's two `vs` items.

FILES: `corrector/corrections.tsv` (15 lines: the 12 reader lines plus the 3 above) and a regenerated `review-int10.txt`, which covers the whole dictionary as before.

QUESTIONS: none blocking. The reader noted that the `build` closures over 325-334 in 0x11/0x02 and 0x11/0x12 hide observable AL=0x12 behaviour under TTF (rows set to 50, `ttf_reset`). The tool accepts them and the reader marked them `ok`, so I left them as they are.