# dx-g7-sbdsp-cmd-01 · sblaster-commands

Slice of lane `dx-g7-sbdsp-cmd`; dictionary `sblaster-commands`, kind `command`, emulator `dosbox-x`.

## Entries

- Written: 28 of 28 listed. Ids: 0x04, 0x05, 0x08, 0x0E, 0x0F, 0x10, 0x14, 0x15, 0x17, 0x1C,
  0x1F, 0x24, 0x2C, 0x38, 0x40, 0x41, 0x42, 0x48, 0x74, 0x75, 0x76, 0x77, 0x7D, 0x7F,
  0x90, 0x91, 0x98, 0x99.
- Not written: none.
- Merged: none (no ranged key covers a listed key; no `merged.tsv`).

## Rows

- `doc` rows: 75. Six entries rest on the emulator alone (0x04, 0x05, 0x08, 0x0E, 0x0F, 0x15).
- `dosbox-x` rows: 43, of which 36 `extra` and 7 `differs`.
- Subjects: doc `is` 32, `write` 22, `when` 21; dosbox-x `when` 29, `is` 7, `write` 7.

## Verdicts on doc rows

- Closures `agrees`: 20. Closures `unfollowed`: 22. Notes `differs`: 7 (0x91 three, 0x90 two,
  0x38 one, 0x41 one). No `absent`.
- `doc` rows on `is` (identification or advice): 32, owing no verdict.

## Closures

see-also 23, version 22, structure 33, decode 28, agrees 20, unfollowed 22, key 4.

## Callees

Added to `pkg/knowledge_rows/callees.json`, all `dosbox-x:` decisions, none changed:
`ESSreg` none:macro; `DSP_SB2_ABOVE`, `DSP_SB201_ABOVE`, `DSP_SB16_ONLY` none:macro;
and as `engine`: `DSP_ChangeMode`, `DSP_PrepareDMA_Old`, `DSP_ChangeRate`, `DSP_AddData`,
`DSP_FlushData`, `MIDI_RawOutByte`, `ESSUpdateFilterFromSB`, `updateSoundBlasterFilter`,
`SetFreq`, `AddSamples_m8`, `FillUp`, `sb16asp_write_current_RAM_byte`,
`sb16asp_next_RAM_byte`, `sb16asp_read_current_RAM_byte`, `DSP_RateLimitedFinalTC_Old`,
`DSP_RateLimitedFinalSB16Freq_New`. `PIC_FullIndex` was already `none:accessor`.

## Documents

- Found and in the table: `SBHWPG.raw.txt`, Creative Labs Sound Blaster series hardware
  programming guide, `maker-guide`, text layer. Added to the lane's
  `pkg/knowledge_index/datasheets.json` with the same capture and digests the lane
  `dx-g7-sblaster` uses.
- Missing: no official document for the SB16 ASP commands (04h, 05h, 08h, 0Eh, 0Fh) or for
  the Waru command 15h. Those six entries are `source: emulator` with `searched` filled; no
  `NEEDS-OCR`.
- Declared official ranges: the 22 per-command sections of chapter 6. The command summary
  tables (lines 2189-2258) are not declared; the detailed sections are the programming model
  quoted here.

## Audit

One read-only audit (`opt-postwork-auditor`) over `rows review`. Eight findings, each checked
against the lines: seven fixed (0x10 row 3 sentence and its closure, 0x38 rows 1 and 2,
0x41 note, 0x91 note line, and the four ADPCM rows 2 that quoted beyond their Output line),
one kept and reported as a question (0x48 row 2).
