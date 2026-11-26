SLICE: dx-g10-vga_xga-02

FIXED: 3
- `vga_xga:register:0x8118` row 1 (reader: over) — quoted Table 15-1's header 5242-5245 beside 5249, and declared 5242-5245 as programming-model lines; the quote now shows which column is I/O and which is packed MMIO.
- `vga_xga:register:0x8118` row 17 (reader: wrong) — the old sentence said bit 11 draws the polygon fill; the code does the opposite: bit 11 becomes bit 3 of the command index, so any command with bit 11 set falls to `default` and is logged as unhandled. Sentence rewritten to that, quote 1451-1453 added, polygon fill dropped.
- `vga_xga:register:0x8148..0x814A` row 2 (reader: over) — quoted 8536-8539, the register heading that names MIN_AXIS_PCNT, and declared 8536-8538 as programming-model lines; region 8536-8541.

KEPT: 0

CHECK: vga_xga `rows check --partial` rc=0 (`official lines 476, owned by an entry 476, owned by none 0; TOTAL entries 38, items 660, open 0, faults 0`).

ALSO CHANGED: none. I re-read every row, closure and negation of the slice's 26 entries (132 rows): the two slips the reader named (a name or column meaning its own quote did not carry, and a mechanism claim its lines did not show) do not repeat; the bit-width `differs` notes already match the masks the code applies, and the reserved-bit `is` rows carry no verdict.

QUESTIONS: none. I judged the one borderline case the reader passed — the `agrees` on `0x8108..0x810A` row 4, where the code stores `val & 0x3FFF` into the same variable the document splits between bits 11-0 (position) and 13-0 (step constant) — as correctly agreed, because one store serves both rows; it is left untouched.

Artifacts: `corrector/corrections.tsv`; `review-vga_xga.txt` regenerated in the slice folder; `corrector/vga_xga.json.before` and `corrector/review-vga_xga.txt.before` kept as the pre-correction copies.