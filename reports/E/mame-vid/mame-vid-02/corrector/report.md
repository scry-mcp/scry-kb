**SLICE**: mame-vid-02 (lane mame-vid). Nothing was corrected: the slice has no dictionaries to correct.

**FIXED**: 0.

**KEPT**: 0. The reader's only line is `INVALID`, with no row judged. The writer wrote none of the 22 entries because the 315-5313 manual is a scan whose text layer is unusable (NEEDS-OCR). The reader's report matches what I found: `pkg/knowledge_rows` holds only `callees.json` and the `sega315_5124*` files.

**CHECK**: I ran `rows check --partial` on each of the three dictionaries and all three exit 3 (INVALID, file not found), because the files do not exist.
- `sega315_5313`: exit 3
- `sega315_5313-regs`: exit 3
- `sega315_5313-device`: exit 3

The mandate asks for exit 0, which is impossible until the dictionaries are written. I did not write them from scratch, because that would be the writer's job and there is no usable official text to quote.

**ALSO CHANGED**: none. I wrote `corrector/corrections.tsv` with one `INVALID` line, and rewrote the three `review-<dictionary>.txt` files to say that no dictionary exists. No dictionary or callee table was touched.

**QUESTIONS**: the writer's open question still stands for the lane coordinator. The slice needs either a `tesseract` re-OCR of the Genesis Software Manual with a new capture added to the document table, or another usable capture of the manual. Slice 01 hit the same blocker for its three 5313 entries. The writer also left `/tmp/mv02-dl`, a download folder it could not remove.