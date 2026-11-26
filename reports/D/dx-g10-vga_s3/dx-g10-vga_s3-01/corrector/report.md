All findings are applied and the check is clean. Final report:

---

**SLICE**: dx-g10-vga_s3-01, dictionary `vga_s3` (24 entries, 28 listed keys), DOSBox-X sources read at the pin `2a43c7335efd91f87bf5582245abdd5b3f18d5d4`.

**FIXED**: 14 (all 14 non-`ok` lines of `reader.tsv`)
- `0x3D5` closed `vga_crtc.cpp 404` (wrong): the store of `vga.config.line_compare` is now the extra note 102; the `structure` closure is gone.
- `0x3D5` closed `vga_crtc.cpp 160` (wrong): `unseen` became a `parent` closure, owner `vcrtc:register:0x07`, whose row 3 quotes 158-160.
- `0x3C0` row 101 (over): quote widened with `vga_attr.cpp 448`, the standard write handler install.
- `0x3C1` row 101 (over): quote widened with `vga_attr.cpp 453` and `426`.
- `0x30` agrees dosbox-x 3 (vs): closure 504-505 removed; row 3 is an `is` row and owes no verdict.
- `0x31` row 101 (vs): text trimmed to chain-4 and mode/handlers; display start is row 4's.
- `0x2D` row 101 (vs): `differs` replaced by `agrees` on row 2 over 442-453 and 454-460 (439-441 structure).
- `0x2E` row 101 (vs): `agrees` on row 2 over 468-479, 480-491, 492 (461-467 structure).
- `0x2F` row 101 (vs): `agrees` on row 2 over 493-502.
- `0x39` row 101 (over): the negation now rests on the write case's whole body, quoted at 92-94.
- `0x4A` row 102 (vs): `agrees` on row 3 over 547-548.
- `0x4A` agrees dosbox-x 2 (agrees-no): now cites 148-149, store and increment.
- `0x4B` row 102 (vs): `agrees` on row 3 over 549-550.
- `0x4B` agrees dosbox-x 2 (agrees-no): now cites 153-154.

**KEPT**: 0.

**CHECK**: `vga_s3` rc=0 with `rows check --partial` (24 entries, 690 items, open 0, faults 0). `rows quote --stamp` rc=0 (0 stamped, 119 already held digests). The full re-check after the last edit: `TOTAL entries 24, items 690, open 0, faults 0`.

**ALSO CHANGED**: none. Every edit answers a line of `reader.tsv`. The second pass over the slice's other `agrees`, `unfollowed` and negations found no repeat of the slips: each `agrees` cites the whole sentence (0x3C0, 0x3C1, 0x31, 0x3A, 0x40, 0x41, 0x42, 0x43, 0x45), the one `unfollowed` (0x3C5 at `vga_seq.cpp 233-234`) cites only the untracked engine call, and every negation rests on a whole body (0x35 at 70-77, 0x38 at 70-71, 0x36 at 712-748, 0x42 at 531-532, 0x43 at 117, 0x48 at 140-145).

**QUESTIONS**: none. The only `--partial` debt the fix adds is the `parent` to `vcrtc:register:0x07`, which is owed until that lane's dictionary lands in the same `knowledge_rows/` folder; it is counted, not hidden.

Files left in the slice: `corrector/corrections.tsv` (14 lines), `corrector/apply.py` (the edit record), and `review-vga_s3.txt` regenerated (1853 lines).