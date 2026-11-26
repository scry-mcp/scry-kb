SLICE
`dx-g7-sbdsp-cmd-01`, lane `dx-g7-sbdsp-cmd`, dictionary `sblaster-commands` (28 entries, emulator dosbox-x). 16 reader lines were not `ok`.

FIXED (15)
- `sblaster:command:0x10` row 7 (`over`): sentence trimmed to the estimate and the 1 kHz cap shown at 2106-2117; the mixer call stays in row 8 (2129).
- `0x14`, `0x24`, `0x2C`, `0x1C` (`agrees-no`): each row split. The DMA-mode half keeps the `agrees` on the handler lines; a new row for "unsigned digitized sound" is closed `unfollowed` on the same `DSP_PrepareDMA_Old` call, because the sign argument is used in `DSP_PrepareDMA_Old` (1371) and in the playback/record paths (1070-1083, 723/742), outside the entry's items. `0x1C` rows 4-5 were renumbered 5-6 with their closure.
- `0x38` row 2 (`unfollowed-no`): `MIDI_RawOutByte` changed from `engine` to `writes` in the callee table, so the closure is `agrees` over 2178.
- `0x40` row 3 (`unfollowed-no`): `agrees` over 2181-2183.
- `0x41` row 5 (`over`): quote 1394-1396 added (playback applies the limit).
- `0x41`, `0x42` row 2 (`unfollowed-no`): `agrees` over 2196-2199.
- `0x91` row 5 (`over`): quote 194 added (the 0x90..0x9F zero-length rows).
- `0x04` row 2 (`wrong`): rewritten to what 1990-1998 say (bit 2 resets the index; comments give bit 7 with bit 3 the access and bits 1/0 the step).
- `0x04` row 4 (`over`): quote widened to 1988-1990.
- `0x08` row 4 (`over`): quote widened to 2015-2020.
- `0x15` row 2 (`over`): quote 1362-1364 added.

KEPT (1)
- `sblaster:command:0x48` row 2 (`agrees-no`). The reader is right: the cited 2204 shows only the size half; the interrupt is raised in `SB_OnEndOfDMA` (882-896). No fix exists inside the rules — an `agrees` may cite only items of the entry's own region (the 0x48 case holds the size store and the LOG call), and no call in that case leads to the interrupt, so a split leaves the interrupt row with no closure of any class. The line that shows the reader right is `src/hardware/sblaster.cpp:888 SB_RaiseIRQ(SB_IRQ_16);`, outside the entry.

CHECK
- `sblaster-commands.json`, `rows check --partial`: exit 0 (28 entries, 431 items, 0 open, 0 faults; official lines 213, owned 213, owned by none 0).

ALSO CHANGED
- Callee table: `dosbox-x:MIDI_RawOutByte` `engine` → `writes` (the call sends the data byte out, which is the effect the row names; its body was not followed).
- `0x1C` rows renumbered 4→5 and 5→6, with the `unfollowed` on the block interrupt moved to row 5, because a row was inserted.
- No header, region, key or other entry changed; `review-sblaster-commands.txt` regenerated in the slice folder, `corrections.tsv` is in `corrector/`.

QUESTIONS
- The rule that blocks `0x48` row 2: a doc row whose emulator behaviour is real but implemented outside the entry's region has no correct verdict — an `agrees` may only cite the entry's own items, an `unfollowed` needs a call the case makes, and `differs`/`absent` would be false. The writer raised the same shape. The same limit forced the four "unsigned" splits to report `unfollowed` for behaviour DOSBox-X does implement.
- Leftover scratch directory `/private/tmp/sbdsp-correct.jdsNyG` (my working copy plus check outputs); its removal was blocked by the harness, so it is yours to delete.