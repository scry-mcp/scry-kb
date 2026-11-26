SLICE dx-int10-03 (dictionary `int10`; entries 0x10/0x12, 0x10/0x12/BL=0x30 as its ranged replacement, 0x10/0x13, 0x10/0x18, 0x10/0x1A, 0x10/0x1B, 0x10/0x1C and 0x00-0x02, 0x10/0x1D, 0x10/0x4F and 0x00-0x0A, 0x10/0x50 and 0x00-0x01)

FIXED (13)

- 0x10/0x12 row 7 (over): quote `int10_modes.cpp 831` added, the `real_readb(BIOSMEM_CURRENT_MODE)` inside INT10_SetCurMode.
- 0x10/0x13 row 2 (unfollowed-no): 707 is `agrees`; it hands `reg_al`.
- 0x10/0x18 row 11 (over): quote `int_dosv.cpp 1412-1415` added; GetSbcsFont indexes the font table by `code`.
- 0x10/0x1C/0x00 row 6 (vs): `extra` to `differs` on row 1; bit 3 is spoken of by rbil61 4132 (quoted by 0x10/0x1C row 3) and the tool takes only a row of the entry.
- 0x10/0x1B row 16 (vs): `extra` to `differs` on a new row 11B; row 11 split so the note names one row.
- 0x10/0x1B rows 19 and 20 (vs): both notes deleted; 758-762 closed as a `structure` closure, the AL=1Bh store stays under row 3's `unfollowed`.
- 0x10/0x4F/0x00 row 13 (vs): note deleted, it restated rows 3 and 4.
- 0x10/0x4F/0x01 row 12 (vs): note deleted; nothing observable departs.
- 0x10/0x4F/0x01 row 2 (unfollowed-no): `agrees` on 824, which hands `reg_cx`, `es` and `reg_di`.
- 0x10/0x4F/0x03 row 5 (vs): `extra` to `differs` on row 4 with `int10_vesa.cpp 556`, the `0x7fff` mask; the `unfollowed` on 834 row 4 removed.
- 0x10/0x4F/0x06 row 3 (unfollowed-no): `agrees` on 874.
- 0x10/0x4F/0x0A row 10 (vs): note deleted; the `agrees` on row 5 widened to 956-962.

KEPT (3)

- `ibm-pc:call:0x10/0x12/0x00`, `/0x01`, `/0x02`, each with the same line: writer.md, "Two things the first slices met", one row for several keys is one ranged entry; `0x10/0x12/BL=0x30` is that entry and the writer's report names the three keys it replaces, and a call key's third part is AH or AL, which 12h does not select.

CHECK

- int10: `rows check --partial` exit 0 (TOTAL entries 104, items 4750, open 0, faults 0).

ALSO CHANGED

- 0x10/0x4F/0x06 row 2: the reader's unfollowed-no slip on a row they passed; 874 hands `reg_bl`, so `agrees`.
- 0x10/0x1B row 11: split into 11 (3992-3996) and 11B (3997-3998) so the note has one row to name.
- 0x10/0x1C/0x00: the `agrees` on 776 row 1 removed to leave the row one class; 776 stays claimed by row 2's `agrees`.

QUESTIONS

- None against a rule. One line is not mine: 0x10/0x12/BL=0x30 row 8 (over) belongs to the slice that holds that entry. Files left: `corrector/corrections.tsv`, `corrector/report.md`, `corrector/check-final.txt`, and `review-int10.txt` regenerated in `dx-int10-03/`.