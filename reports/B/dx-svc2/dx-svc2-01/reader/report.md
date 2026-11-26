SLICE dx-svc2-01 (int33, 28 entries, `ibm-pc:call:0x33/0x00/0x00` to `0x1B`). Rows read: 246 (doc and dosbox-x notes). Closures read: 67 (agrees and unfollowed). I wrote `reader.tsv` and `times.tsv` in the reader folder.

Verdicts over the 313 judgements:

| Verdict | Count |
|---|---|
| ok | 294 |
| vs | 12 |
| wrong | 2 |
| over | 2 |
| agrees-no | 3 |
| the rest (`party`, `unfollowed-no`, `unreadable`) | 0 |

Two process notes:
- I read the DOSBox-X source at the pin `2a43c733…` with `git show`, because the working tree of `/Users/marcos/Code/dosbox-x-presence` is at another commit and its line numbers are shifted. The quoted lines match the pin.
- I opened `check-int33.txt` and saw its per-entry counts before I saw your instruction not to read counts. My verdicts do not use it.

Every line that is not `ok`:

- **0x00 row 10: vs.** The note is `absent` for row 4 (AX is 0000h when the driver is not installed). But `switch (reg_ax)` case 0x00 (mouse.cpp 1598-1599) means AX already holds 0000h on entry. With `Mouse_Drv` false the block 2022-2030 is skipped and AX is returned as 0000h, the documented value.
- **0x03 row 8: vs.** The sentence also says BX is FFFFh if the right button is pressed, instead of BL/BH. Official line 5346 speaks of BX, so this is a `differs` against row 2, not an `extra`.
- **0x04 row 9: wrong.** "Current rounded position": `POS_X` is `(int16_t)mouse.x & mouse.gran_x` (mouse.cpp 161). That is a mask that truncates, not a rounding. The quoted lines 1640-1646 show only the name.
- **0x05 row 9: vs.** With BX=0xFFFF, BX holds the wheel count and CX, DX the last scroll position. Official lines 5373-5375 speak of BX, CX and DX as outputs, so this is a `differs`, not an `extra`.
- **0x05 row 10: vs.** NEC mouse AX, CX, DX and BX (left button data). Official lines 5372-5375 speak of those registers, so it is a `differs`.
- **0x06 row 9: vs.** Same as 0x05 row 9, against lines 5390-5392.
- **0x06 row 10: vs.** Same as 0x05 row 10, against lines 5389-5392.
- **0x07 row 10: over.** The sentence drops the condition `assume_max_x == 0` at line 1743. With that value nonzero, no range from 0 sets the screen maximum.
- **0x07 row 11: vs.** "Sets no range" departs from official row 2 (the horizontal range is defined, line 5397). It is a `differs`.
- **0x08 row 10: over.** The sentence drops the condition `assume_max_y == 0` at line 1812.
- **0x08 row 11: vs.** "Sets no range" departs from official row 2 (line 5406).
- **0x09 row 12: vs.** The sentence itself says "in another layout" for the ES:DX bitmap that official rows 5 and 9 (lines 5419, 5431-5434) describe. That is a `differs`.
- **0x10 row 8: vs.** NEC mouse "instead of a screen region" departs from official rows 2-4 (lines 5504, 5506-5507).
- **0x12 row 13: vs.** NEC mouse stores BX as the drawing plane, while official row 3 (lines 5538, 5540) gives BH and BL other meanings.
- **0x13 row 7: vs.** NEC mouse "no threshold is stored" departs from official rows 2-3 (lines 5546, 5548).
- **0x18 row 14: wrong.** "AX is set to neither 0018h nor FFFFh". AX is 0018h on entry (case 0x18, mouse.cpp 1979). The body 1980-1981 stores nothing and the handler returns at 2165, so AX stays 0018h, the documented success value.
- **0x0A agrees row 4: agrees-no.** Line 1869 stores `textAndMask` unconditionally (lines 1868-1870 run for any BX). It is stored for the hardware cursor too, which is more than "with the software cursor", and no `extra` note says so.
- **0x0A agrees row 5: agrees-no.** Same for `textXorMask` at line 1870.
- **0x13 agrees row 5: agrees-no.** Line 1944 only stores the threshold. `git grep doubleSpeedThreshold` at the pin finds only the declaration (244), the init (1529) and that store (1944). Nothing doubles the motion, so the row's behaviour is not done anywhere.

Judgement call, not a finding: I accepted every `place` row as `ok`, although "its switch on AX" is not in the case-label line it quotes (the `switch` is closed as key at 1598). I also accepted "captured" as a gloss for `MOUSE_IsLocked`.