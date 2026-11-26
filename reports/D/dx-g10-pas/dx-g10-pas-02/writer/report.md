SLICE dx-g10-pas-02 (lane dx-g10-pas, dictionary `pas`, emulator dosbox-x).

WRITTEN 13 of 13: `pas:register:0x1802`, `0x1803`, `0x8000`, `0x8001`, `0x8002`, `0x8003`, `0xF000`, `0xF001`, `0xF002`, `0xF003`, `0xF400`, `0xF401`, `0xF802`. Two of them rest on the official capture (`0x1802` on 1B8Ah, the MV101's MIDI Compare Time register, 4 doc rows; `0x8001` on 8389h, the Sample Size Configuration register, 7 doc rows); the other eleven are notes of the emulator. The dictionary went from 28 to 41 entries and its declared official lines from 598 to 639 (I added the ranges 3759-3774 and 2096-2120, all owned). No key needed merging, so there is no `merged.tsv`.

NOT WRITTEN none.

CHECK `pas`, exit code 0 for `rows check … --partial` and 0 without `--partial`
(`TOTAL entries 41, items 1221, open 0, faults 0`). `rows review` exits 0.

DOCUMENTS none found, none added: `PASTECH-DeveloperToolkitReference.raw.txt` (Media Vision, July 1992, class maker-guide, text ocr, `pdftotext -raw` 26.10.0) was already in the lane's table from slice 01. NEEDS-OCR none. The capture has no section for 1B8Bh (offset 0x1803), 8388h, 838Ah, 838Bh, F388h-F38Bh, F788h, F789h or FB8Ah, so those entries say `source: emulator` and cite the code.

OLD ENTRY WRONG
- `0x1802` was "YM3802 register 6 (banked)": the document names 1B8Ah the MIDI Compare Time register and states that Yamaha 3802 programming is not covered. The entry carries the document's name, with the old one as an alias; the original board's banked byte is an `extra` note.
- `0x1803` (1B8Bh) has no document section at all; it stays an emulator-only entry.
- `0x8001` was "system configuration 1": 8389h is the document's Sample Size Configuration register. DOSBox-X stores the byte and does use D2 (16-bit samples) and gives reserved D3 and D4 their own meanings, but selects no compression ratio and applies no over-sampling; the doc rows are `variant: mv101` because the original PAS does not decode the offset.
- All the other listed offsets are addressed by the document's absolute numbers minus the 388h base, which is how 1B8Ah and 8389h were matched to 0x1802 and 0x8001.

QUESTIONS none. The independent audit found two sentences that outran their lines (the original-PAS fall-through note claimed "every other offset" past an earlier switch, and `0x8002` row 4 omitted the nonzero-divider condition); both are reworded, and `0x1803` row 4 now quotes the earlier switch it refers to.

CALLEES one decision added, none changed: `dosbox-x:PAS_ApplySBCompat` = `engine` in `callees.json`, and the name added to the dictionary's `engine` list.