All corrections are in place and both checks pass. Here is the report.

**SLICE** mame-e2-sound-01, dictionary `pokey` (15 entries, 29 keys).

**FIXED** (5 reader findings):
- `pokey:register:0x0A:write` row 4 — widened the quote to pokey.cpp:983-986, where "SKSTAT is also an active low input port" and `data = m_SKSTAT ^ 0xff` show the active-high internal state; 1084 still shows the clear.
- `pokey:register:0x0B:write` row 7 — sentence now "only when the two low bits of SKCTL are not both zero", matching `if (m_SKCTL & SK_RESET)` with `SK_RESET` 0x03 (pokey.cpp:180, 1089).
- `pokey:register:0x0E:write` row 8 — `vs` changed from `extra` to `differs` with row 2: official line 20801 speaks of the disable, so the SEROC handling in 1112-1121 departs from it.
- `pokey:register:0x0E:write` closure `agrees mame 2` — the entry as handed over carries no such closure; the disable path is at 1104-1108, now cited by the differs note 9.
- `pokey:register:0x0F:write` row 17 — sentence now "sets the serial shifters to 1", matching pokey.cpp:1149-1150.

**KEPT** (2):
- `pokey:register:0x09:read` row 4 — the row also quotes 21358-21359: "Read by OS into shadow CH when key is hit. The OS has a get character / function which converts the keycode to ATASCII".
- `pokey:register:0x0B:write` row 11 — "eight pots" is the loop bound `for (int pot = 0; pot < 8; pot++)` at pokey.cpp:1287, inside the quoted 1280-1288.

**CHECK**: `pokey` exit 0 with `--partial` (TOTAL entries 15, items 580, open 0, faults 0); a full `check` without `--partial` also exits 0.

**ALSO CHANGED** (rows no reader refuted):
- `pokey:register:0x0D:write` row 5 — same slip the reader called wrong in the POTGO note: "when the two low bits of SKCTL are set" reworded to "not both zero", matching pokey.cpp:1096.
- `pokey:register:0x0B:write` row 11 — added quote 1296-1303 for "marks a pot ready when its callback returns 0", the one clause its quotes did not carry.

**QUESTIONS**: the dictionary changed at 14:31, after the reader's 14:25 review: the `agrees` closure the reader refuted is no longer on disk, and the reader's row numbers no longer match the entries' `n` (the IRQEN notes are now 8 and 9, not 9 and 10). Corrections are judged against the file as handed over. `review-pokey.txt` was regenerated in the slice folder; `corrections.tsv` is in `corrector/`.