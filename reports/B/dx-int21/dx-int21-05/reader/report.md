SLICE dx-int21-05 (lane dx-int21, dictionary int21).

- Rows read: 246 across 24 entries. The four ids `0x21/0x58/0x00`, `0x21/0x58/0x01`, `0x21/0x58/0x02`, `0x21/0x58/0x03` listed in `entries.tsv` have no entry in `pkg/knowledge_rows/int21.json` and no section in `review-int21.txt`, so there were no rows to read for them; recorded as a header line in `reader.tsv`.
- Closures read: 240 (66 `agrees`, 3 `unfollowed`, 171 item closures).
- Verdicts: ok 472, over 5, vs 5, agrees-no 4. Nothing else.

Every line that is not `ok`:

1. `0x21/0x5A` row 6 — over. `0x02` is not in the cited lines; DOSERR_FILE_NOT_FOUND is 2 at include/dos_inc.h:447 (true around: include/dos_inc.h:447).
2. `0x21/0x5A` row 13 — over. The literal 0 is quoted but "whatever CX holds" is not shown; the whole function never reads reg_cx (true around: src/dos/dos_files.cpp 1881-1915).
3. `0x21/0x5A` row 16 — over. Line 2710 alone does not show the path read from DS:DX at 2709 (true around: src/dos/dos.cpp 2709-2710).
4. `0x21/0x53` row 10 — over. The cited lines compute clusters and shift but show no write; the block is written at 2595-2602 (true around: src/dos/dos.cpp 2595-2602).
5. `0x21/0x5C` row 15 — over. The share gate is quoted but "a network alone does not enable it" negates the whole case, unquoted (true around: src/dos/dos.cpp 2745-2765).
6. `0x21/0x55` row 10 — vs. Extra whose subject is official: "makes DX current" is row 6's "(DOS 2.0+) sets current PSP to DX", and the DX/SI inputs are rows 2 and 3.
7. `0x21/0x60` row 20 — vs. Extra whose subject is official: the copy to ES:DI is row 8's "buffer filled with the qualified name"; only the callee's name is extra.
8. `0x21/0x5D/0x00` row 11 — vs. Extra whose subject is official: loading the register values is row 3's "DPL contains all register values"; only the word count is extra.
9. `0x21/0x5A` closed rbil61:INTERRUP.G 8455-8456 — vs. COMPAQ DOS 3.31 is an MS-DOS version the line names, and such lines got doc rows (rows 8-11); this one owes a doc row, not a version closure.
10. `0x21/0x60` closed rbil61:INTERRUP.H 2032-2034 — vs. The line states MS-DOS 7.00's behaviour ("even MS-DOS 7.00 only return the local drive path"); it owes a doc row naming the version.
11. `0x21/0x50` agrees dosbox-x 2 — agrees-no. Cites only the SetPSP store at dos.cpp 294; BX's hand-off is line 2551, uncited, so the in-BX part is not shown.
12. `0x21/0x5D/0x00` agrees dosbox-x 4 — agrees-no. Cites DOS_21Handler, which the table leaves to entry 0x21 (shared), and dos.cpp 2787 shows no store to AX; the row needs an unfollowed or an effect in the callee's body.
13. `0x21/0x5E/0x00` agrees dosbox-x 5 — agrees-no. Cites the 16-byte write at dos.cpp 2833 but not the 15 blanks appended at 2827, so "padded with blanks" is not shown.
14. `0x21/0x60` agrees dosbox-x 4 — agrees-no. The error branch shows CF and AX but not "the buffer is unchanged"; the whole if/else at dos.cpp 2897-2903 is what shows it.

`reader.tsv` records every verdict with its evidence; `times.tsv` holds the start and end stamps. No other file was edited.