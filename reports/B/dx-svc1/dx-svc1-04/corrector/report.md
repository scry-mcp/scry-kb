SLICE dx-svc1-04 (int31: 0x31/0x02/0x11-0x13, 0x31/0x03/0x00-0x06, 0x31/0x04/0x00-0x01, 0x31/0x05/0x00-0x0B, 0x31/0x06/0x00-0x03)

FIXED 3

- `ibm-pc:call:0x31/0x03/0x00` row 6: added quote `rbil61:INTERRUP.N` 3734 ("Return: CF clear if successful") beside 3737-3738.
- `ibm-pc:call:0x31/0x03/0x01` row 5: added quote 3781 beside 3784-3785.
- `ibm-pc:call:0x31/0x03/0x02` row 5: added quote 3804 beside 3807-3808.

KEPT 0 — no reader verdict was wrong.

CHECK int31.json `rows check --partial` → exit 0 (TOTAL entries 54, items 1048, open 0, faults 0; the three corrected entries 25, 20 and 22 quotes, faults 0).

ALSO CHANGED none. The sweep found no repeat: every other doc row in the slice that says "CF is clear" already quotes a span opening on its `Return: CF clear if successful` line (0x31/0x02/0x11-0x13, 0x31/0x03/0x03-0x06, 0x31/0x04/*, 0x31/0x05/*, 0x31/0x06/*, all verified line by line). The slice holds no `agrees` or `unfollowed` closure; its emulator halves are `absent` notes (each on the whole body callback.cpp 197-200, confirmed to log and return CBRET_NONE) and one `place` note per entry, and the whole-body quote each cites holds.

Files written: `corrector/corrections.tsv` (3 rows, fixed) and `review-int31.txt` regenerated in the slice folder (`rows review`, exit 0).

QUESTIONS none.