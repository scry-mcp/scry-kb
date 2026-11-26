SLICE
`dx-g8-vother-02`, lane `dx-g8-vother`, dictionary `vother` (kind `register`, scope `vother`), DOSBox-X only. The 27 listed keys are the register file behind the CRTC ports: MC6845 registers R0-R17, the Hercules InColor and HGC+ extensions at 0x14-0x1C, and the Tandy palette at 0x10-0x1F.

WRITTEN
22 entries, holding all 27 listed keys (five pairs the datasheet describes in one paragraph are one ranged entry each):
`vother:register:0x00`, `0x01`, `0x02`, `0x03`, `0x04..0x05`, `0x06`, `0x07`, `0x09`, `0x0A..0x0B`, `0x0C..0x0D`, `0x0E..0x0F`, `0x10..0x11`, `0x14`, `0x15`, `0x16`, `0x17`, `0x18`, `0x19`, `0x1A`, `0x1B`, `0x1C`, `0x10..0x1F`.

94 rows: 46 `doc` (18 `is`, 15 `write`, 12 `read`, 1 `bits`) and 48 dosbox-x notes (27 `extra`, 21 `differs`). 8 closures `agrees`, 17 `structure`. The 12 MC6845 entries are `source: official`; the 9 Hercules ones are `source: emulator`; the Tandy palette is `source: official` (see QUESTIONS).

NOT WRITTEN
None. `slice_complete.py` answers "all entries written", rc=0.

CHECK
- `vother`: `rows check --partial` rc=0 (50 entries, 976 items, 0 open, 0 faults; official 155 lines, all owned). `rows check` without `--partial` is also rc=0.
- One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review`: 13 findings, all verified against the sources and all fixed. The substantive ones: an `agrees` on the cursor-location pair whose cited high-half store is 8 bits, not the document's 6 (now `differs`); four read notes saying "the byte last written" where the write masks the value (now "the stored byte"); an R3 read note that ignored the non-Tandy `else`; a Tandy note saying "any other index" over an arm that is only the switch's default; a resize note claiming "changes R4" where the test is the written byte against the stored one; and the Hercules 0x17-0x1B note copied from 0x14-0x16 where the condition is InColor only, not InColor-or-HGC+.

DOCUMENTS
- MC6845: capture already in `~/.local/state/scry/documents/` and row already in scry-core's document table; nothing downloaded, nothing added. The dictionary now names it (variant `6845`) and declares 12 ranges of its capture as the register file's programming model.
- Tandy 1000 SL Technical Reference: already in the package table; its lines 832-843 (the palette address register and remapping) added to the dictionary's `official` ranges.
- No NEEDS-OCR.

OLD ENTRY WRONG
Nothing contradicted. Every hint in `entries.tsv` matched the lines it pointed at (the Tandy 8-bit vertical total, the MCGA/Olivetti/3270 8-bit start-address high byte, the InColor-only 0x17-0x1C cases, the palette index that wraps at 0x10). `candidates.md` is also consistent with the code; it was used only as a pointer.

QUESTIONS
1. The listed keys force an overlap the base will not load. `vother:register:0x10..0x1F` (Tandy palette) contains `vother:register:0x10..0x11` (light pen) and `0x16`-`0x1C` (Hercules). `index.py::_overlap` refuses two registers or commands of one dictionary whose numbers overlap unless `access` tells them apart, and here the write-only Hercules entries and the write-only palette range cannot be told apart by `access`. `rows check` does not test this, so the slice closes, but the base will skip all but the first entry loaded. Either the keys need a device or scope split, or the base rule needs an exception for registers reached through different ports of one dictionary. No row is blocked by it today.
2. Whether prose about the palette hardware is a document's programming model. The Tandy manual describes the palette's address register and remapping (832-843) but never gives the index values 0x10-0x1F; I wrote the entry as `source: official` with a doc row for the address register and an emulator `extra` note for the indexes, and added 832-843 to `official`. The alternative reading is `source: emulator` for that entry, which would have left the header's Hercules-only `searched` block standing as its provenance (the auditor flagged that as wrong).

CALLEES
None added, none changed. Every call met (`VGA_StartResize`, `VGA_ATTR_SetPalette`, `tandy_update_palette`) is already an engine function in the header.

Files in the slice folder: `review-vother.txt`, `counts.md`, `times.tsv`, plus `entries.py` and `merge.py` (the authored entries and the merge into the lane's dictionary). The dictionary changed at `pkg/knowledge_rows/vother.json` only; the document tables were not touched.