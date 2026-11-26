SLICE core-board1-01

Rows read: 348 (doc rows and emulator notes). Closures read: 460 (212 `agrees` or `unfollowed`, 248 closed items). The review prints `pit8253:register:0x00`, `0x01` and `0x02` as one entry, `0x00..0x02`, so I read it as one.

Verdicts: ok 736, over 16, wrong 12, vs 13, agrees-no 19, unfollowed-no 12, party 0, unreadable 0. `reader.tsv` and `times.tsv` are in the reader folder, and the row counts match a separate grep of the review files. The helper scripts (`parse_review.py`, `build.py`, `v_*.py`) sit beside them; `reader.tsv` is generated from them. A row counts as `ok` only if I read its lines. The `v_*.py` overrides hold the verdicts that are not `ok`.

Short labels below: dev = device entry, 0-2 = `0x00..0x02`, 3 = `0x03`, rd/wr = register read/write, cmd = command entry.

**over**
- pit8253 dev, row 20: the quote stops at "the current", the noun is on line 609.
- pit8253 dev, row 26: "modes 2 and 3" appears only in the figure captions (655, 681).
- pit8253 dev, row 204: the delay of N-1 ticks is shown, but not that OUT goes low at count 1 (316-318).
- pit8253 dev, row 103: "the largest count" is at pit8253.cpp 221-222, not in 901-908.
- pit8253 dev, row 105: `m_clockin == 0` means no clock frequency is set, not a stopped clock (1166-1187).
- pit8253 0-2, row 206: "after the first byte" is at timer.cpp 707-715, not in 716-726.
- pit8253 0-2, row 104: `m_clockin != 0` is "a clock frequency set", not "running".
- pit8253 3, row 213: line 867 only reduces the local `mode`; the store is at 869.
- pit8253 3, row 102: "which the count write calls" is at pit8253.cpp 1043, 1058, 1074, not cited.
- pic8259 dev, row 217: line 330 only logs; "the normal nested mode runs instead" is not shown.
- pic8259 dev, row 101: lines 89 and 92-93 are conditions; the single return is at 113-116.
- pic8259 dev, row 113: A5 kept from ICW1 is set at pic8259.cpp 252, not in 157.
- pic8259 0x00 rd, row 201: the negation covers 253-256 only; the whole ICW1 branch is 249-256.
- cmd 0x10..0x1F, row 103: "next write to port 0x01 is an ICW2" needs pic8259.cpp 335-345.
- cmd 0x20..0x27, row 202: line 272 only logs; "the EOI is carried out" is the rest of the branch, 271-286.
- cmd 0x40..0x47, row 201: line 293 is a comment; the 010 form comes from the branch at 271-293.

**vs**
- pit8253 0-2, row 205: dosbox-x `absent` should be `differs`; an unhandled write to 0x41 is logged at `LOG_WARN` (iohandler.cpp 62-90).
- pit8253 3, row 101: mame `absent` should be `differs`; the latch stays held and 1017 clears `m_rmsb`.
- pit8253 3, row 104: mame `extra` should be `absent` against row 18; the empty 8253 read-back body (977-981) is the whole body.
- pic8259 dev, row 215: `differs` shows no difference from row 37.
- pic8259 dev, row 216: `differs` shows no difference from row 38.
- pic8259 dev, row 220: should be `absent` over the whole ICW4 case body (316-334), not `differs` on a comment.
- pic8259 0x01 wr, row 102: the store of the buffered-mode bits is an `agrees` closed on the store, not a `differs`.
- cmd 0xC0..0xC7, rows 201 and 202: the refusal is logged at 292, so these are `differs`, not `absent`.
- cmd 0x68..0x6F, rows 101, 102, 103: a lone TODO comment (270) shows no observable difference; the class is `absent` over the OCW3 body.
- cmd 0x48..0x4F, row 101: same lone TODO comment as above.

**agrees-no**
- pit8253 dev, mame row 8: lines 386-391 hold only a condition and a local; counting and OUT are in the else branch (391-413).
- pit8253 dev, mame row 30: lines 666-669 hold only a condition and a local; counting and OUT are in the else branch (671-704).
- pit8253 dev, mame row 10: the first-byte branch head (1078-1080) is not cited, its comment says MSB, and "loads on the next CLK pulse" is missing.
- pit8253 dev, mame row 40: the trigger that sets the flip-flop (1138-1139) is not cited.
- pit8253 dev, mame row 28: MAME loads N, not N-1 (609, 619, 627); only the durations match.
- pit8253 dev, mame row 36: the mode 0 and mode 4 lines hold only a condition and a local, and mode 3 triggers only when `m_clockin == 0` (1117-1119).
- pit8253 dev, mame row 44: only mode 0's call site (405) is cited; the call sites of modes 1, 4, 5 (462, 704) and the reloads of modes 2 and 3 (535, 609, 619) are missing.
- pit8253 dev, dosbox-x row 10: lines 334-335 only freeze the counter; "OUT low" and the next-pulse load are missing.
- pit8253 dev, dosbox-x row 13: "after a trigger" is not shown, and `set_gate` sets OUT low at once (242-246).
- pit8253 dev, dosbox-x row 25: the end-of-half-cycle condition (191-194) is not cited.
- pit8253 dev, dosbox-x row 43: the mapping of 0 to 0x10000 is at 616-621, not cited.
- pit8253 3, mame row 19: the COUNT bit test (942) is not cited.
- pit8253 3, mame row 21: the STATUS bit test (930) is not cited.
- pit8253 3, mame row 34: the status read at 814-819 is not cited.
- pic8259 dev, mame row 23: line 256 only clears `m_irr`; the low-to-high test is at 65.
- pic8259 dev, mame row 10: the return of the low address (157) is not cited.
- pic8259 dev, mame row 13: in 8086 mode the ISR bit is never set with AEOI (101-102), not reset at the end.
- pic8259 dev, mame row 46: no cascade line is activated; this is what differs notes 107 and 110 say for rows 43 and 44.
- pic8259 dev, dosbox-x row 46: same, a function call (568-572), as notes 221 and 223 say.

**unfollowed-no**
- pit8253 dev, dosbox-x row 15 (242-248): its own effects establish the retrigger.
- pit8253 dev, dosbox-x row 36 (240-267): its own effects establish the trigger modes and OUT high in modes 2 and 3.
- pit8253 dev, dosbox-x row 41 (250-260): its own effects establish edge and level sensitivity.
- pit8253 3, mame rows 12, 13, 14 (1003-1009): the lines show only D5 D4 tested, dispatching to `readback(1)`.
- pit8253 3, mame row 33 (1105-1106): SC == 3 dispatches to `readback_command`.
- pit8253 3, dosbox-x rows 3 and 29 (1194-1196): the handler table has no read for 0x43.
- pit8253 3, dosbox-x row 33 (901-905): case 3 latches the selected counters.
- pit8253 3, dosbox-x row 18 (902-909): the D3-D1 selection and COUNT/STATUS gating are shown.
- pic8259 dev, dosbox-x row 20 (542): `vector_base + level`, the same shape MAME has as an `agrees`.

**wrong**
- pit8253 dev, closed mame 913-916 as `unseen`: it arms `m_phase = 1`, which rows 19 and 24 rest on.
- pit8253 dev, closed mame 1141-1142 as `unseen`: "clock input is stopped" is not what the line says, and `flush_output` drives OUT high in modes 2 and 3.
- pic8259 dev, closed mame 432 as `unseen`: `state_t::READY` is the operating state, not "expects ICW1".
- pic8259 dev, closed dosbox-x 101 as `structure`: `input&=~bit` stores edge-detect state.
- pic8259 0x00 wr, parent closures mame 262-273, mame 287-298 and dosbox-x 287-294: each named owner holds only part of the range; the rest is held by other command entries (list in `reader.tsv`).
- cmd 0x68..0x6F, closed mame 266-269 and dosbox-x 258-261 as `unseen`: the reason names another entry, so they are parent closures.
- cmd 0x48..0x4F, closed mame 266-269 and dosbox-x 258-261 as `unseen`: same.
- cmd 0x48..0x4F, closed mame 271-272 as `unseen`: it stores the SMM bit, which this entry's row 2 is about, and 0x68..0x6F closes it as an `agrees`.