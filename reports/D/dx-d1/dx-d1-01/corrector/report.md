SLICE: dx-d1-01 (dictionary `irqs`, emulator dosbox-x).

FIXED: 17.

- `ibm-pc:irq:0` row 4: added timer.cpp 441 and 1096, which show the event re-armed after every counter-0 tick.
- `ibm-pc:irq:1` row 3: quotes now 261-264 (KEYBOARD_SetPort60, `auxchanged=(val&AUX)>0`) and 270-273.
- `ibm-pc:irq:3` row 3 and `ibm-pc:irq:4` row 3: added serialport.h 441-442 and serialport.cpp 1134, which tie the array index to the COM name and to the irq.
- `ibm-pc:irq:5` row 2 and `ibm-pc:irq:7` row 3: quotes now follow port number to name to irq (parport.cpp 81, 82-84, 202-206, 255, 406, 360-361).
- `ibm-pc:irq:6` agrees on row 2: added floppy.cpp 1410-1414, the result phase that calls raise_irq.
- `ibm-pc:irq:7` row 1: quote widened to INTERRUP.A 985-987, which names the LPT1 printer adapter.
- `ibm-pc:irq:9` row 3 and `ibm-pc:irq:12` row 2: sentences trimmed to "It may be masked..."; the quoted notes name no actor.
- `ibm-pc:irq:9` row 4: sentence now says "a callback for IRQ 9"; 12389-12390 and 472-481 show it, and the vector line 10451 belongs to entry 13.
- `ibm-pc:irq:10` row 1 and `ibm-pc:irq:11` row 1: trimmed to "IRQ10/IRQ11 is reserved."; no line of their sections names the AT.
- `ibm-pc:irq:12` row 3: added keyboard.cpp 261-264 before 265-268.
- `ibm-pc:irq:12` agrees on row 1: added keyboard.cpp 144 (PS/2 mouse), mouse.cpp 157 (MOUSE_IRQ = 12) and 2411-2413 (hwvec 0x74, RealSetVec) at the pin.
- `ibm-pc:irq:14` agrees on row 1 and `ibm-pc:irq:15` agrees on row 2: added ide.cpp 3319-3326, the device raising the IRQ when a command completes.

KEPT: 0.

CHECK: irqs `rows check --partial` rc=0.

ALSO CHANGED: `ibm-pc:irq:1`, the agrees on row 2. The reader refuted row 3's quote for not showing KEYBOARD_SetPort60; the same verdict had the same gap for "data is received from the keyboard". I added a second `agrees` closure over keyboard.cpp 261-264, the lines the note now quotes. No row text changed.

QUESTIONS: none.

Note: my scratch run directory `/tmp/corrector-irqs.OHqVPL` (dictionary copies, review diff, edit script) is still there; the harness refused its removal, so it is left for you to delete.