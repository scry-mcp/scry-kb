Wrote `reader.tsv` (20 rows) and `times.tsv` in the slice's reader folder.

**SLICE** dx-g9-kbc8042-02
**rows read** 20
**closures read** 0
**verdicts** ok 18, over 2

Every line that is not `ok`:

- `kbc8042:register:0xFF` row 102 — `over`. The sentence has three claims (a timer sends 0xAA and 0x00; the reinitialised keyboard reports scan-code set 1 rather than 2), but its quotes carry only the sends (282-283) and the bare `keyb.scanset=1;` (3005). Nothing quoted shows that a timer calls that body (the registration is line 627) or that line 3005 is inside `KEYBOARD_Reset` (starts at 2983), so neither link is visible in the row. True around: `src/hardware/keyboard.cpp:627` and `2983-3005`; the fix is a wider quote.
- `kbc8042:register:0xEB` row 2 — `over`. The quotes stop at the guard `if (keyb.ps2mouse.reporting && keyb.ps2mouse.mode == MM_STREAM)` (211-212) and the button assignments (200-202). The claims that a packet is queued and that it carries the current button state rest on lines 225-235, which are not quoted, and on 200-212 being inside `KEYBOARD_AUX_Event` (the signature at 188 is not quoted either). True around: `src/hardware/keyboard.cpp:188` and `211-241`; the fix is a wider quote.