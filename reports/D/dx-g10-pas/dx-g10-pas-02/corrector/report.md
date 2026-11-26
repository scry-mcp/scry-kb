All corrections are applied and verified. Final report:

**SLICE**: dx-g10-pas-02 (dictionary `pas`, lane dx-g10-pas)

**FIXED**: 6
- `pas:register:0x1802` row B — added quote `pas.cpp:624`, the line mapping `ym_reg[2]` to YM3802 register 6 (and `ym_reg[1]` to register 5).
- `pas:register:0x1802` row C — added quote `pas.cpp:624` for the same register-number mapping.
- `pas:register:0x1803` row 4 — added quotes `pas.cpp:730` and `753-756`; `orig` is `PAS_ORIGINAL` and its branch returns before the second switch, which is what makes the "Plus and 16" qualifier true.
- `pas:register:0x8001` row C — added quote `pas.cpp:59` (`SC2_16BIT = 0x04`, so D2); trimmed the "no compression ratio is selected" absence, which no quoted line shows, and the over-sampling absence stays in row E with its whole body.
- `pas:register:0x8001` row D — added quote `pas.cpp:59` (`SC2_12BIT = 0x08`, `SC2_MSBINV = 0x10`, so D3 and D4).
- `pas:register:0x8001` row E — added quotes `pas.cpp:893` (the store to `sys_conf[1]`) and `773` (the read returns it); the whole fetch body already showed it never tests the over-sampling bits.

**KEPT**: 0. The reader was right on all six.

**CHECK**: `pas` (`pkg/knowledge_rows/pas.json`), `rows check --partial` exit 0; the full `rows check` also exit 0 (41 entries, 1221 items, open 0, faults 0, all 639 official lines owned).

**ALSO CHANGED**: None. The second pass over the slice's other notes (`0x8000`, `0x8002`, `0x8003`, `0xF000`–`0xF003`, `0xF400`, `0xF401`, `0xF802`, `0x1802` A/D/E, `0x1803` 1-3) found no repeat of the two slips: every register number they name has its mapping line quoted in the entry, and every negation (whole-body `nothing`-style, "returns without storing", "leaves ... unchanged") cites the whole body or the source comment that shows it.

**QUESTIONS**: None. `review-pas.txt` regenerated in the slice folder; `corrections.tsv` and `check-after-corrector.txt` are in the corrector folder.