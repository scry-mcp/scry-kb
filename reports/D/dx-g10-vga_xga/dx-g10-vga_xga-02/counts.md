# dx-g10-vga_xga-02: counts

## Entries
- listed: 28
- written: 18 (0x8118, 0x81A0, 0x81C0, 0x81C4, 0x81C8, 0x81CC, 0x81D0, 0x81D4, 0x81D8, 0x81DC, 0x81E0, 0x81E4, 0x81E8, 0x81EC, 0x81F0, 0x81F4, 0x81F8, 0x81FC)
- merged into an existing entry: 10 (see merged.tsv): 0x82E8 and 0x86E8 into 0x8100..0x8102; 0x8AE8 into 0x8108..0x810A; 0x92E8 into 0x8110; 0x96E8 into 0x8148..0x814A; 0x9AE8 into 0x8118; 0xA2E8 into 0x8120; 0xA6E8 into 0x8124; 0xAAE8 into 0x8128; 0xAEE8 into 0x812C
- not written: none

## Rows
- doc: 81
- dosbox-x notes: 19

## Verdicts, per doc row whose subject is not `is` (50)
- agrees: 25
- differs: 16 (+3 differs notes on `is` rows: the reserved bits of 0x81E8 and 0x8118, and the reserved allocation values of 0x81EC)
- unfollowed: 9 (all through XGA_DrawCmd in 0x8118)
- absent: 0
- extra: 0

## Callees
- added: dosbox-x:XGA_DrawCmd = engine (the drawing engine; declared in the header's `engine`)
- added: dosbox-x:XGA_SetDualReg = writes
- changed: none

## Documents
- found: S3-Trio64.raw.txt and S3-Trio64VPlus.raw.txt, already in the lane's document table and in ~/.local/state/scry/documents/
- added: none
- NEEDS-OCR: none

## Tool state
- rows check --partial: exit 0
- slice_complete.py: all entries written (exit 0)
