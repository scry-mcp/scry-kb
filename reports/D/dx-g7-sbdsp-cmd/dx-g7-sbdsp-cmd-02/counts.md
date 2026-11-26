# dx-g7-sbdsp-cmd-02 · sblaster-commands

Slice of lane `dx-g7-sbdsp-cmd`; dictionary `sblaster-commands`, kind `command`, emulator `dosbox-x`.
Source slice 01's 28 entries were already in the dictionary and are untouched; `rows check`
covers both halves.

## Entries

- Written: 28 of 28 listed. Ids: 0x16, 0x30..0x33, 0x34, 0x35, 0x45, 0x47, 0x80, 0xA0,
  0xB0..0xCF, 0xD0, 0xD1, 0xD3, 0xD4, 0xD5, 0xD6, 0xD8, 0xD9, 0xDA, 0xE0, 0xE1, 0xE2, 0xE3,
  0xE4, 0xE7, 0xE8, 0xF2, 0xF3, 0xF8.
- Not written: none.
- Merged: none. The two ranged keys (`0xB0..0xCF`, `0x30..0x33`) were ranged in `entries.tsv`
  already; no listed key is covered by another entry, so no `merged.tsv`.

## Rows

- Rows: 114. `doc` rows 71, `dosbox-x` rows 43.
- `doc` subjects: `is` 25, `when` 29, `write` 17.
- `dosbox-x` subjects: `is` 18, `when` 14, `write` 11.
- Eleven entries rest on the emulator alone, `source: emulator` with `searched`: 0x45, 0x47,
  0xE0, 0xE2, 0xE3, 0xE4, 0xE7, 0xE8, 0xF2, 0xF3, 0xF8.

## Verdicts on doc rows

- The 46 non-`is` doc rows each carry one class: closures `agrees` 14, closures `unfollowed`
  23, notes `differs` 7, notes `absent` 2.
- The 25 `is` doc rows owe none.
- `differs` notes sit on: 0xB0..0xCF row 3 (FIFO bit undecoded), 0xD1 row 4 and 0xD3 row 3
  (the completion delay), 0x30..0x33 rows 6 and 2 (commands unimplemented), 0x34 row 3 and
  0x35 row 3 (MIDI input never reaches the DSP read path).
- `absent` notes sit on: 0xD1 row 5 and 0xD3 row 4 (version 1.xx does not pause the DMA).

## Closures

see-also 20, version 19, structure 32, decode 28, key 3, agrees 14, unfollowed 23.

## Callees

Added to `pkg/knowledge_rows/callees.json`, and to the dictionary header's `engine` list where
the decision is `engine`; no existing decision changed:
`PIC_AddEvent`, `PIC_RemoveEvents`, `DSP_PrepareDMA_New`, `DSP_SetSpeaker`,
`Register_Callback`, `SB_RaiseIRQ` as `engine`; `GetDMAChannel` as `none:accessor`.

## Documents

- Found and used: `SBHWPG.raw.txt`, Creative Labs Sound Blaster series hardware programming
  guide, `maker-guide`, text layer. Already in the lane's document table from slice 01; nothing
  added, nothing downloaded, no `NEEDS-OCR`.
- Declared official ranges: the sections of chapter 6 this slice covers, 2286-2297, 2367-2407,
  2524-2531, 2571-2576, 2586-2627, 2628-2713 (as the per-command ranges listed in the header).
- Missing: the guide documents no command above E1h and none of 45h/47h, so those eleven
  entries are `source: emulator`.

## Audit

One read-only audit (`opt-postwork-auditor`) over `rows review` of these 28 entries, asked for
a sentence that says more than its lines and for an `agrees` whose lines do not show its row.
Two findings, both verified against the lines and fixed:

- 0x35 row 4 claimed no interrupt comes on MIDI input, a negation its cited body does not show
  (line 2561 arms the very flag). The sentence now says only what the body shows.
- 0xD6 row 3, 0xD4 row 3 and 0xD5 row 3 claimed the 16-bit/Bxh scope and "both modes" over a
  body that neither named. Each `agrees` now cites its case label and the whole shared body, so
  the scope and the absent auto-init test are inside the cited lines.
