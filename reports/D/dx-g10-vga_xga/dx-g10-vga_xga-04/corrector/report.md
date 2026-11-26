SLICE dx-g10-vga_xga-04 (dictionary `vga_xga`, emulator dosbox-x, 18 entries / 28 listed keys)

FIXED 11

- `0xA4F8` row 4 — added the quote of `XGA_VIRGE_2D_ALL`'s body (dosbox-x:src/hardware/vga_xga.cpp 2394-2398); 2870-2871 only named the macro.
- `0xA4FC` row 6 — same macro quote added beside 2874-2875, 3072, 3084.
- `0xA504` row 4 — same macro quote added beside 2905-2906.
- `0xA504` agrees dosbox-x 2 — added the place 268 (`rect_width = ((val >> 16ul) & 0x07FF) + 1`), so the verdict now cites both the height store (267) and the width store.
- `0xA508` row 4 — same macro quote added beside 2909-2910.
- `0xA50C` row 4 — same macro quote added beside 2913-2914.
- `0xA96C` row 5 — split: row 5 now carries the upward half with its condition ("with the last pixel withheld") and the END1 end-x half (quote 9454-9457); new row 5b carries the downward half (quote 9458-9461).
- `0xA974` row 2 — added quote 9493-9494, where the S11.20 format is stated.
- `0xAD6C` row 2 — added quote 9551-9552 (S11.20).
- `0xAD74` row 2 — added quote 9582-9583 (S11.20).
- `0xA500` row 1c — added quotes 2896-2901 (the AD00 case with its own poly2d group) and 3070-3073 (the block that picks the group), so "three groups" and the read at 3085 are both shown.

KEPT 0 (no reader verdict was wrong)

CHECK vga_xga rc=0 (`rows check --partial`, `TOTAL entries 69, items 1397, open 0, faults 0`)

ALSO CHANGED

- `0xA96C`: the document line 9462 ("tailed explanation.", the tail of "See the programming examples...") closed as `see-also`. No reader refuted it; the split of row 5 shortened its quote to 9461 and the official region would otherwise leave that line open.

QUESTIONS none (no check rule believed wrong)

Files left in `corrector/`: `corrections.tsv`, `check-vga_xga.txt`, `fix.py`, `add_seetalso.py`. `review-vga_xga.txt` regenerated in the slice's folder (`rows review`, rc=0, whole dictionary). No commit, no test, no other model.