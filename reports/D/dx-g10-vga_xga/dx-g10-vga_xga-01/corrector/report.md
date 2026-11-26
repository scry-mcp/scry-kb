SLICE: dx-g10-vga_xga-01 (lane dx-g10-vga_xga, dictionary vga_xga)

FIXED: 18
- 16 rows 1 (`is`) of entries 0x8100..0x8102, 0x8104..0x8106, 0x8108..0x810A, 0x810C..0x810E, 0x8110, 0x8120, 0x8124, 0x8128, 0x812C, 0x8134..0x8136, 0x8138..0x813A, 0x813C..0x813E, 0x8140, 0x8144, 0x8148..0x814A — the reader was right that "packed" lives in the column header (datasheet:S3-Trio64.raw.txt:4386-4389), not in the row's line. Entry 0x8100 now owns 4386-4389, widened its region and row-1 quote to 4386-4390 and names table 13-1; a line may have one owner, so the other fourteen rows drop "packed" and keep exactly what their line pairs.
- 0x8190 row 5 — the reader was right that 9263 says "this field" (the DDA accumulator) only. The quote is now 9263, 9274 and 9282 (the same VSYNC sentence once per field), and 9274 and 9282 were added to the official range and the entry's region.
- 0x8198 `agrees dosbox-x 2` and `agrees dosbox-x 3` — the reader was right that regmask's value is not in the cited lines. Each verdict now cites 2634-2637 (regmask = 0xFFF on ViRGE/VX, 0x7FF on earlier cards) beside its store.

KEPT: 0

CHECK: vga_xga exit 0 (`rows check --partial`, 20 entries, 306 items, 0 open, 0 faults; official lines 205, all owned).

ALSO CHANGED: none outside the rows the reader refuted. Within 0x8140 row 1, besides dropping "packed", the addresses were corrected from "8140" to "8140 and 8142": line 4405 pairs PIX CNTL with 8140 and MULT MISC2 with 8142, so the refuted row also said more than its line.

Files: `corrector/corrections.tsv` (18 lines, one per reader line); `review-vga_xga.txt` regenerated in the slice folder; `callees.json` untouched.

QUESTIONS: none.