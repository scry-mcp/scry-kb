**SLICE**: dx-int10-04, dictionary `int10`, 22 entries (AX PC / J3 / EGA RIL tail). `corrections.tsv` written in the corrector folder; `review-int10.txt` regenerated in the slice folder.

**FIXED**: 45 (of the reader's 51 non-`ok` lines). The `over` lines were mostly a quote that stopped one line short of what the sentence names: the case label (1011 for case 0x51, 1104 for 0x52, 1134, 1173), the section's own return or buffer line (7514-7519, 7523-7528, 7538-7540), the loop bound and the 16x16 test (1031-1038), the J3 condition (1135), the CRTBIOs name (1154-1156, 1180-1181), the answered address (1203-1207, 1197-1200), and `regs = 0`'s initialisation (int10_misc.cpp 189-191 in the F2/F3 notes). Two sentences were trimmed where the line gives no unit (BL height "in bits", 7517/7526) and three reworded where the sentence claimed more than the case does (0x82 row 3, 0xFA place and row 3b, 0xFF place). The eight `agrees-no` were rebuilt on the code that does the row: 1028-1031 and 1029-1031 (reg_bh/reg_bl), 1060-1063 and 1061-1065, 1057-1058 beside 1089-1091 (ES:BP), 1158-1159 and 1161-1163 (BL=FFh and the else), 271-274 plus 1221 (CL and ES:BX), 1227 (ES:BX). Ten `unfollowed-no` were rebuilt as `agrees` on the handler line that hands the register: 1215, 1218, 248-257 (the multi-register branch writes bl then bh at both ports), 1221, 1224 (rows 2/3/5 of F3), 1230 (rows 2/3 of F5).

**KEPT**: 6, each with the line that shows the reader wrong:
- `0x52/0x00` row 3, `unfollowed` 1118 — `nothing` cites one whole body that calls only a `none:*`/`writes` callee (`src/scry_core/knowledge/cited.py:220-237`, `_nothing`); SetVTRAMChar is `engine` and 1110-1118 also store through `real_writew`, so the case cannot be closed `nothing`.
- `0xF2` row 6, `unfollowed` 276 — same rule; the body calls IO_Read/IO_Write (`engine`) and stores through `mem_writeb` at 274.
- `0xF3` row 6, `unfollowed` 294 — same rule; the body's only writes are the engine's port writes.
- `0xF5` row 4, `unfollowed` 338 — same rule; 327-338 write ports through `IO_Write` (`engine`) and the one store, 341, is a local.
- `0xFE` row 5, `unfollowed` 1239 — the "unchanged" case has no else to cite, and the whole case stores `reg_di` at 1240, so a `nothing` closure over 1238-1243 faults on that store; the answer turns on DOSV_CheckCJKVideoMode, an engine.
- `0xFF` row 4, `unfollowed` 1246 — 1246 calls WriteCharTopView, an `engine`, which a `nothing` body may not call.

**CHECK**: `int10` — `rows check --partial` exit 0 (`TOTAL entries 104, items 4750, open 0, faults 0`).

**ALSO CHANGED** (rows no reader refuted, same slip):
- `0x83` row 1 — "breaks before the AX CRT BIOS test" was outside its quote 1174-1179; trimmed to "and breaks."
- `0xDB` row S — "only its comment names it" is a negation resting on two lines; widened to the whole case 1210-1213.

**QUESTIONS**: none of the check's rules, but one limit worth naming: for `0xF3` row 5 ("ES:BX points to a buffer of CL bytes") the handler line 1224 shows ES:BX and no agreeing closure can also show the CL-byte loop, because the loop writes ports through `IO_Write`, which the callee table calls `engine` and `cited.py` does not count as an effect. The row now agrees on 1224; the CL-byte half stays visible only in row 9's note. Changing `IO_Write` to `writes` would be a fleet-wide callee decision, not this slice's.