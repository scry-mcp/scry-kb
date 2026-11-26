All six reader findings are corrected and the dictionary is green. Final report:

**SLICE** dx-int21-06 (int21, keys 0x21/0x63 to 0x21/0x6F)

**FIXED** 6
- `0x21/0x6A` row 1 (`over`): sentence trimmed to "Commit a file, a DOS 4.0+ call."; line 2969 says no "internal" (2980 says it for 6Bh).
- `0x21/0x69` row 14 (`wrong`): now says CH takes the disk-drive IOCTL category 0x08 and AX the request 0x440D, with CX restored (3168-3169 store `reg_ch` and `reg_ax`, 3171 restores CX); CL and the "CX=0x08" claim dropped.
- `0x21/0x6F` row 19 (`vs`): row 8 split. Lines 3199-3201 are now row 23 ("Where the function is unsupported..."), closed `agrees` over 3417-3421; row 8 keeps 3196-3198; row 19 is now a `differs` against row 8 ("the success and error returns never happen..."), which is what 3417-3421 actually shows.
- `0x21/0x65` row 15 (`over`): quotes widened with `dos.cpp` 396-397 and `dos_system.h` 35, which show the store into `dos.errorcode` and its value 0x0001.
- `0x21/0x65/0x21` `agrees dosbox-x 2` (`agrees-no`): the agrees now cites 3011 (`data = SegPhys(ds) + reg_dx`), the line that hands DS:DX to the work.
- `0x21/0x65/0x22` `agrees dosbox-x 2` (`agrees-no`): same, 3011 added.

**KEPT** 0.

**CHECK** int21 `rows check --partial`: exit 0 (168 entries, 15205 items, open 0, faults 0).

**ALSO CHANGED** — `0x21/0x6F` row 8, which no reader refuted: its third clause could not be agreed while row 8 carried it, and could not be differed while the code matched it, so the clause moved to new row 23 and row 8 was trimmed to its success and error halves. The `structure` closures of `0x21/0x65/0x21` (3010-3011) and `0x21/0x65/0x22` (3010-3012) were restored to their original lines after an intermediate edit put the input line in the doc row instead of the verdict, which `rows check` rejected.

**QUESTIONS** none.

`corrector/corrections.tsv` is written and `review-int21.txt` regenerated in the slice folder.