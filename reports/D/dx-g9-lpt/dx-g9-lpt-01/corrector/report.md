SLICE dx-g9-lpt-01

FIXED 1
- `lpt:register:0x3BC`, agrees on doc row 4: the verdict cited only `printer.cpp:2564` (`return dataregister;`), which read alone does not show that the byte a read gives is the last one written. Added `printer.cpp:2571` (`dataregister = (uint8_t)val;`) as a second agrees place, the same shape the entry's own `differs` on row 5 uses. `rows review` now prints "2 places" there. Recorded in `corrector/corrections.tsv`.

KEPT 0
- `reader.tsv` holds 103 verdicts, all `ok`; none refuted. The reader's `report.md` says the same ("Lines that are not `ok`: none").

CHECK
- lpt: `rows check --partial` rc=0, TOTAL entries 9, items 269, open 0, faults 0 (run after the edit).

ALSO CHANGED
- None. `callees.json` untouched; the dictionary differs from the writer's by the single added closure, verified with `diff -u`.

Review of the slice's `agrees`, `unfollowed` and negations, done myself against the pinned source (`parport.cpp`, `printer.cpp`, `printer_redir.cpp`, `iohandler.cpp` read at the lines cited):
- the three `read-only` agrees (`0x279`/`0x379` row 3) rest on `parport.cpp:240-246` (no write handler for `i == 1`) plus the whole empty `IO_WriteBlocked` body; the default write path (`IO_WriteDefault`) also stores nothing, so the negation holds;
- the `agrees` on the status rows 5-8 of `0x3BD` and on the control rows of `0x3BE` are each closed on a store or on the initializer `status = 0x1f`, and `0x1f` sets or clears exactly the bits the sentences claim;
- `0x3BD` row S ("never busy") cites the whole `isBusy()` body returning false; row U cites the whole read body for "bit 2 is never set by a read";
- no `unfollowed` closure exists in the slice; no note claims a line that a conflicting closure also claims.

QUESTIONS
1. The emulator's data and control registers are one global each, not one per port: `printer.cpp:2558` (`static uint8_t dataregister;`), `:2573` (`uint8_t controlreg = 0x04;`), and every handler ignores its `port` argument (`(void)port;` at 2562, 2569, 2577, 2655, 2681). With two printer backends enabled, a byte written to one port is returned by a read of the other. No row of the slice says this. It contradicts nothing written, so I did not add it; should each data/control entry carry an `extra` note for it (a new row), or is that the lane owner's call for a later slice?
2. `0x3BD` row 8 (`Bit 2 is clear when an interrupt has occurred; on a PS/2 it is a printer -ACK`) has two documented readings and the `agrees` cites the one line that covers the first; the PS/2 reading has no emulator evidence either way in this code (the status is synthesized identically for every machine). I left it as the reader passed it; splitting the row would need PS/2-mode evidence nobody gathered.