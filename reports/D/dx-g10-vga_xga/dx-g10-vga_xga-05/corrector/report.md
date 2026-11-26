SLICE: dx-g10-vga_xga-05 — dictionary `vga_xga`, 15 entries, 8 reader lines not `ok`.

FIXED: 8

1. `vga_xga:register:0xAD7C` / `agrees dosbox-x 4` — added an `agrees` place at `vga_xga.cpp:2325-2326`, where bits 28 and 29 reload the right and left edge accumulators from the polygon start registers; the 2958 store alone only kept the bits.
2. `vga_xga:register:0x850C` / row `11` — removed the `extra` note: doc row 5 quotes bits 9-6, so the subject is official, and the `agrees` on 3153-3154 already returns eight free slots.
3. `vga_xga:register:0x8504` / `agrees dosbox-x 5` — replaced with a `differs` note on row 5 over `2419-2430`: only 10b resets the engine; 01b leaves it as it is.
4. `vga_xga:register:0x8504:read` / row `8` — removed the `extra` note: sixteen free slots and the idle engine are doc rows 4 and 5, already agreed on 3135-3136.
5. `vga_xga:register:0x8590` / `agrees dosbox-x 2` — added an `agrees` place at `2441-2442`, where the stored bit 1 selects the 0x0FFC or 0xFFFC buffer mask and base mask.
6. `vga_xga:register:0x8594` / row `6` — now `differs` on row 3: the store keeps only bits 15-2 and the read returns that value, so bit 16 is neither held nor returned.
7. `vga_xga:register:0x8118` / row `18` — now `differs` on row 4, citing 3127 and 3170-3172: the word read always sets AE, the 9AE9 byte read sets it only while the image transfer port waits; the row 4 `agrees` on 3127 was removed so the row has one class.
8. `vga_xga:register:0xBEE8` / `agrees dosbox-x 11` — the verdict now cites `351-362`: 351 is the post-increment of `read_sel`, 362 the return of `control2` for index 0A.

KEPT: 0 — every reader line was right. Each was checked against the datasheet lines it names (S3-ViRGE 9598-9624, 11020-11171, 11272-11327; S3-Trio64V+ 8752-8757, 9010-9167) and against `vga_xga.cpp` lines 2325-2326, 2419-2431, 2441-2442, 2958, 2980-2986, 3125-3155, 3170-3172, 351-362.

CHECK: `vga_xga` rc=0 with `rows check --partial` — `TOTAL entries 80, items 1770, open 0, faults 0`. `callees.json` untouched (sha 042c4e57..., unchanged).

ALSO CHANGED: none. The second pass over every other `agrees`, `unfollowed` and negation of the 15 entries found no repeat of the four slips: no other `agrees` is a store where the row names a use (8598, 859C, 81EC's stores match definitional rows); no other `extra` note's subject is spoken by its entry's official region (the remaining extras are internal storage, immediate DMA, read-back, cycle cost, out-of-range folding and reset seeds); every emulator negation is carried by a whole body or its full read arm.

QUESTIONS: two, both about the tool's rules meeting a true row.
- The 12-line cap on a note quote (2419-2431 is 13 lines) forces the `differs` note on 8504 row 5 to cite 2419-2430, one brace short of the whole body the negation rule asks for. Is the whole-body rule meant to yield to the quote cap, as here?
- `_agrees` refuses a branch-only line, so the increment half of BEE8 row 11 (`351`, `switch (xga.read_sel++)`) cannot be cited alone; the verdict had to widen to 351-362 and carry the other cases. Is a `store` item owed for the increment in the lister?