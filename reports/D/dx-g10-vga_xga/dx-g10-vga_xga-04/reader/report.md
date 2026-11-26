SLICE dx-g10-vga_xga-04

Rows read: 91. Closures read: 77 (36 agrees/unfollowed verdicts, 41 `closed ... as structure`). Total judged: 168.

Counts: ok 157, over 10, agrees-no 1.

Every line that is not `ok`:

- `vga_xga:register:0xA4F8` row 4 (dosbox-x extra) — **over** — quote 2870-2871 calls `XGA_VIRGE_2D_ALL` but its three-group body is not quoted (true around: dosbox-x:src/hardware/vga_xga.cpp 2394-2398); 3072 and 3083 show the A8F8 read.
- `vga_xga:register:0xA4FC` row 6 (dosbox-x extra) — **over** — quote 2874-2875 calls `XGA_VIRGE_2D_ALL` but its three-group body is not quoted (true around: dosbox-x:src/hardware/vga_xga.cpp 2394-2398); 3072 and 3084 show the A8FC read.
- `vga_xga:register:0xA504` row 4 (dosbox-x extra) — **over** — quote 2905-2906 calls `XGA_VIRGE_2D_ALL` but its three-group body is not quoted (true around: dosbox-x:src/hardware/vga_xga.cpp 2394-2398).
- `vga_xga:register:0xA504` agrees dosbox-x 2 — **agrees-no** — 2906 and 267 store only the height (bits 10-0); the row's width field is stored at vga_xga.cpp:268 `rect_width = ((val >> 16ul) & 0x07FF) + 1;`, not cited.
- `vga_xga:register:0xA508` row 4 (dosbox-x extra) — **over** — quote 2909-2910 calls `XGA_VIRGE_2D_ALL` but its three-group body is not quoted (true around: dosbox-x:src/hardware/vga_xga.cpp 2394-2398).
- `vga_xga:register:0xA50C` row 4 (dosbox-x extra) — **over** — quote 2913-2914 calls `XGA_VIRGE_2D_ALL` but its three-group body is not quoted (true around: dosbox-x:src/hardware/vga_xga.cpp 2394-2398).
- `vga_xga:register:0xA96C` row 5 — **over** — the upward END0 rule is conditioned at 9455 "with a don't draw the last pixel instruction"; the sentence states it unconditionally and drops the END1 end-x half.
- `vga_xga:register:0xA974` row 2 — **over** — "S11.20 format" is not in 9483-9486; it is stated at 9493-9494 (true around: S3-ViRGE.raw.txt 9493-9494).
- `vga_xga:register:0xAD6C` row 2 — **over** — "S11.20" is not in 9542-9544; it is stated at 9551-9552 (true around: S3-ViRGE.raw.txt 9551-9552).
- `vga_xga:register:0xAD74` row 2 — **over** — "S11.20" is not in 9573-9575; it is stated at 9582-9583 (true around: S3-ViRGE.raw.txt 9582-9583).
- `vga_xga:register:0xA500` row 1c (dosbox-x differs) — **over** — quotes 2879-2882 and 2888-2891 give two groups, not three, and 3085 lacks the block selection that picks the group (true around: dosbox-x:src/hardware/vga_xga.cpp 2896-2901, 3070-3073).

Written: `reader/reader.tsv` (169 lines, 168 verdicts) and `reader/times.tsv`. No edit anywhere else.