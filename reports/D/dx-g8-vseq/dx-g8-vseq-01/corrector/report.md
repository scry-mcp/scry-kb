SLICE
dx-g8-vseq-01, lane dx-g8-vseq, dictionary `vseq`, emulator `dosbox-x`. All 26 non-ok reader lines addressed; `corrections.tsv` and `review-vseq.txt` regenerated.

FIXED 16
- `vseq:register:0x3C5` 2 (over): text trimmed to "All registers within the sequencer are read/write".
- `vseq:register:0x3C5` 104 (over): second quote widened to 274-277 so the `IS_VGA_ARCH` guard is cited.
- `vseq:register:0x3C4` 102 (wrong): reader right; text now says the mask is 4 bits (6 on S3, 3 on Tseng) and the masked value is stored and reads back; quote 86 added.
- `vseq:register:0x3C4` 103 (over): second quote widened to 274-277.
- `vseq:register:0x00` 1 (over): quote widened to 2826-2828.
- `vseq:register:0x00` agrees 1 (agrees-no): agrees now cites 247 (read) and 148 (write).
- `vseq:register:0x01` 1 (over): quote widened to 2847-2849.
- `vseq:register:0x01` agrees 2 (agrees-no): agrees now cites 155 and 160-161 (the blanking).
- `vseq:register:0x01` agrees 1 (agrees-no): agrees now cites 250 and 155.
- `vseq:register:0x02` 1 (over): quote widened to 2903-2905.
- `vseq:register:0x02` agrees 1 (agrees-no): agrees now cites 253 and 177.
- `vseq:register:0x03` 1 (over): quote widened to 2931-2936.
- `vseq:register:0x03` 101 (over): quote widened to 191-192.
- `vseq:register:0x03` agrees 1 (agrees-no): agrees now cites 189-198 and 256.
- `vseq:register:0x04` 1 (over): quote widened to 3015-3016.
- `vseq:register:0x04` agrees 1 (agrees-no): agrees now cites 259 and 218.

Every widened heading quote needed its `layout` closure removed (2826, 2847, 2903, 2931, 3015).

KEPT 10
- `vseq:register:0x3C4` agrees 2 — 86 stores the index in `write_p3c4`, the function registered to 0x3c4 (place row 103 quotes 272, 274-277); a registration call is not an effect, so a verdict cannot cite the port; the `seq(index)` dispatch is `vseq:register:0x3C5` rows 101-103.
- `vseq:register:0x00` agrees 2 — `docs/new-emulator.md`: "A row about what a stored bit is for is closed on the store, and its sentence says the bit is stored"; the row says "A write stores SR at bit 1" and 148 is that store.
- `vseq:register:0x00` agrees 4 — same stored-bit rule; "A write stores ASR at bit 0", 148.
- `vseq:register:0x01` agrees 3 — stored-bit rule (SH4 at bit 4, 155); the absent read of 0x10 is a search, not a line.
- `vseq:register:0x01` agrees 5 — stored-bit rule (DC at bit 3, 155); the divide is `vga_draw.cpp` 7609-7611, outside the entry's regions.
- `vseq:register:0x01` agrees 6 — stored-bit rule (SL at bit 2, 155); the every-other load is `vga_draw.cpp` 8137/8154, outside the entry's regions.
- `vseq:register:0x01` agrees 8 — stored-bit rule (8/9 Dot Clocks at bit 0, 155); the dot clocks are `vga_draw.cpp` 7603, outside the entry's regions.
- `vseq:register:0x02` agrees 2 — stored-bit rule (M0E-M3E at bits 0-3, 177 with 178-179); the mask application is `vga_memory.cpp` 338/653, outside the entry's regions.
- `vseq:register:0x04` agrees 2 — stored-bit rule (CH4 at bit 3, 218 with 223-224); the chain-4 selection is `vga_memory.cpp`, outside the entry's regions.
- `vseq:register:0x04` agrees 5 — stored-bit rule (EM at bit 1, 218); the 64-256KB effect is `vga_memory.cpp`, outside the entry's regions.

CHECK
- `vseq.json`: `rows check --partial` exit 0 — 7 entries, 389 items, 0 open, 0 faults; official lines 257, owned by an entry 257, owned by none 0.
- `rows review` exit 0.

ALSO CHANGED
None. The re-read for the repeated slip found it in the stored-bit rows already listed under KEPT, all covered by the same rule; no other agrees, unfollowed or negation needed a change.

QUESTIONS
- The check's rule that a verdict may only cite items of the entry's own regions leaves no way to show a row whose effect the emulator implements in another file: `vseq:register:0x01` row 5 (the divide is `vga_draw.cpp` 7609-7611) can only be closed on the store, which is what the stored-bit rule allows but what the reader read as insufficient. If the reader's test is the intended one, the check would need to admit regions elsewhere (`vga_draw.cpp`, `vga_memory.cpp`) and the callee/engine list to grow with them.