SLICE dx-bios-03 (lane dx-bios; dictionaries int15, int16; 28 entries)

FIXED 19: every line of `reader.tsv` that was not `ok`, in int16 (0x16/0x03 rows 2-6, 11, 12; 0x16/0x13 row 2 and its `agrees dosbox-x 2`; 0x16/0x14 row 3) and in int15 (0x15/0x53/0x0A rows 19-24; 0x15/0x53/0x13 `agrees dosbox-x 3`; 0x15/0xE8/0x20 `agrees dosbox-x 13`; 0x15/0x50 row 17). The two `agrees` that were refuted became `differs` notes (0x16/0x13 row 2 on 1452-1456 and 1472-1476; 0x15/0xE8/0x20 row 13 on 7592-7596 and 7598-7601), and the 0x15/0x53/0x13 closure was split into 7514-7517 and 7519-7527.

KEPT 0. Every reader verdict held against its lines; none needed a line to show the reader wrong.

CHECK: int15 exit 0 (50 entries, 3626 items, 0 open, 0 faults); int16 exit 0 (13 entries, 365 items, 0 open, 0 faults), both with `rows check --partial`.

ALSO CHANGED (same slip as the reader's, no reader verdict):
- int15 `ibm-pc:call:0x15/0x53/0x0B` row 15: "stores CX 0 for every event and never sets bit 0" rested on three store lines; quotes widened to the three event branches and the no-event branch (7376-7413).
- int15 `ibm-pc:call:0x15/0x49` row 9: "never the DOS/V or DBCS mode distinction" rested on the `if` half only; quote widened to the whole case (7670-7677).

Written in the slice: `corrector/corrections.tsv`, `review-int15.txt`, `review-int16.txt` (regenerated after the last edit).

QUESTIONS: none.