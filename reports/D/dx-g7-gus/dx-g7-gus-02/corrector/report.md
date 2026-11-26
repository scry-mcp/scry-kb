**SLICE** dx-g7-gus-02, dictionary `gus`, emulator dosbox-x.

**FIXED** 3 reader lines (4 edits including one dependent closure):
- `ibm-pc:register:0x0D` row 2 (`over`): the document gives bits 0-2 (1253-1265, 1277-1281) and marks bit 7 `(READ)` at 1291; gus.cpp:333 stores `val & 0x7f`. The sentence now says "bits 0-2 are stored" instead of "the byte is stored".
- `ibm-pc:register:0x0D` row 3 (`over`): same slip, fixed the same way ("bits 3-5 are stored"), lines 1267-1271 and 1283-1287.
- `ibm-pc:register:0x45` row 4 (`vs`): lines 961 (bit 1) and 969 (bit 5) both say Reserved (Set to 0), so an official line speaks of the subject; the note is now `differs` on row 2, its quote widened to gus.cpp 1170-1179, and its sentence carries the agreeing half ("stores the byte, sets the timers' IRQ enables from bits 2 and 3, but uses reserved bits 5 and 1 for the 2X6 capture and AdLib data capture"). The `agrees` closure over 1170-1179 row 2 was removed: with a `differs` note on that row it was two classes and red (check first reported exactly that fault). The widened note quote claims all 26 items.

**KEPT** 0. The reader was right on all three lines.

**CHECK** `gus`: `rows check --partial` exit 0 — `TOTAL entries 43, items 898, open 0, faults 0`.

**ALSO CHANGED** (no reader line refuted it; same slip the reader found): `ibm-pc:register:0x49` row 3 said "the byte is stored", but line 1007 marks bit 6 `(Read)`; it now says "these bits are stored", scoped to the bits the row names (3-5, 7). The other rows that say "stored" were read against their lines and left alone: none of them carries a read-only bit whose storage the sentence would overclaim.

Files written: `corrector/corrections.tsv`, and `review-gus.txt` regenerated in the slice folder.

**QUESTIONS** One defect met outside my slice, left untouched because the mandate confines edits to the entries of `entries.tsv`: entry `ibm-pc:register:0x307` (slice 01's port entry) closes gus.cpp:1165 `parent` with `owner: "ibm-pc:register:0x43"`, but no such entry exists (the entry is `0x43..0x44`). That is why the full `rows check` (without `--partial`) is exit 1 while `--partial` is 0. The fix is the owner string; it belongs to the slice that wrote 0x307.