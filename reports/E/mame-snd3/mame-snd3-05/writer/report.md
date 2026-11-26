**SLICE**
mame-snd3-05, dictionary ym2610, mame only. Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd3/mame-snd3-05`.

**WRITTEN**
22 of 22, all `ym2610:register:<key>` ids:
- Official (18): 0x70..0x7F, 0x80..0x8F, 0x90..0x9F, 0xA0..0xA3, 0xA4..0xA7, 0xA8..0xAB, 0xAC..0xAF, 0xB0..0xB3, 0xB4..0xB7, 0x100, 0x101, 0x102, 0x108..0x10D, 0x110..0x115, 0x118..0x11D, 0x120..0x125, 0x128..0x12D, 0x130..0x13F.
- `source: emulator` with `searched` filled (4): 0xFF, 0x140..0x14F, 0x150..0x15F, 0x160..0x16F.

**NOT WRITTEN**
None.

**CHECK**
- `rows check --partial` on ym2610: exit 0 (50 entries, 1055 items, 0 open).
- `rows check` without `--partial` on ym2610: exit 0.
- The outputs are in `check-ym2610.txt` and `check-ym2610-whole.txt`.

**DOCUMENTS**
- Found: none new.
- Added: none.
- NEEDS-OCR: none.
- The YM2610 capture already in the table was enough.
- I widened the `official` ranges in the ym2610 header for the lines I own. Counts and the lines left out on purpose are in `counts.md`.

**OLD ENTRY WRONG**
- 0xFF: the manual has no ID code. The old dictionary treated it as documented. It is now `source: emulator`.
- 0x128..0x12D: the manual's register map labels $28 to $2D as End ADDR.(L), while its description calls them End Address(H). MAME uses them as the high byte, so that row is a `differs` note.
- 0x108..0x10D: the manual draws the channel level (ACL) across D5 to D0. MAME reads only the low five bits.
- AMS table in 0xB4..0xB7: MAME's own comment asks why full sensitivity gives 4.9 dB and not the manual's 11.8 dB.

**QUESTIONS**
- 0x140..0x14F, 0x150..0x15F and 0x160..0x16F are `source: emulator`, following the ym2608 second-bank precedent. The manual does speak of them, but only through the allocation map (lines 614 to 617) and the per-parameter cells, and each line has one owner.
  - 0x130..0x13F owns the map lines.
  - The first-bank entries own the cells.
  - A register entry needs its own doc row, so I found no way to give these three a doc row without owning lines twice.
  - The reader of ym2608 flagged the same pattern as weak. A rule letting an entry quote lines closed `elsewhere` would remove the need.
- The `rows review` output cuts long accessor lines (for example `ymfm_adpcm.h` lines 106 and 107 at "choffs + 0x"). The auditor read that as the row not being visible, though the real lines show 0x18 and 0x28.

**CALLEES**
- None added or changed. `callees.json` is unchanged.

**Audit.** The `opt-postwork-auditor` returned 14 findings. I read each against the source.
- I fixed these:
  - A wrong line, 1850 instead of 1853 for the ADPCM-A shift.
  - Notes that did not quote the shift, the stop and the comparison lines.
  - "Two bits" wording the lines do not show.
  - The OPNA engine line missing from the 0xB4..0xB7 verdicts and the second-bank notes.
  - An overstated "only mention" in the 0xFF search note.
  - Rows that mixed a "drawn as --" part into a write row, now split into a write row and an `is` row.
- I left the write-route `agrees` on the "$xx is ..." label rows, the same form slice 04 uses for ADPCM-B.
- The audit was the single closing pass.

Other files in the folder: `counts.md`, `times.tsv` and `review-ym2610.txt`.