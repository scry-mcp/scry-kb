# vother, slice dx-g8-vother-02: what was written and what it cost

## Entries

Written: 22 entries holding all 27 keys of `entries.tsv`.

- 12 entries for the MC6845 register file: `0x00`, `0x01`, `0x02`, `0x03`, `0x04..0x05`,
  `0x06`, `0x07`, `0x09`, `0x0A..0x0B`, `0x0C..0x0D`, `0x0E..0x0F`, `0x10..0x11`.
  Five pairs the datasheet describes in one paragraph are one ranged entry each, holding ten
  listed keys.
- 9 entries for the Hercules InColor and HGC+ extensions: `0x14` to `0x1C`. No maker document
  exists for them (the dictionary's `searched` records the five places), so they are
  `source: emulator`.
- 1 entry for the Tandy palette registers, `0x10..0x1F`, `source: official`: the Tandy 1000 SL
  manual describes the palette (lines 832-843 of its capture, added to the dictionary's
  `official` ranges), and the emulator's note says which indexes reach it.

Not written: none. `slice_complete.py` answers "all entries written" (rc=0).

## Rows

94 rows: 46 of `doc` and 48 notes of dosbox-x.

- doc rows by subject: 18 `is`, 15 `write`, 12 `read`, 1 `bits`.
- dosbox-x notes by `vs`: 27 `extra`, 21 `differs`, none `absent` or `place`.

## Verdicts

8 closures `agrees` (one per doc row whose subject is not `is` and whose code does what it
says) and 17 closures `structure` over the case labels and switch paths. Every doc row whose
subject is not `is` carries one verdict class.

## Callees

None added and none changed. The work ran on the `callees.json` the slice inherited; the calls
met are engine functions the header already names (`VGA_StartResize`, `VGA_ATTR_SetPalette`,
`tandy_update_palette`).

## Documents

- Motorola's MC6845 datasheet: its capture `MC6845.raw.txt` was already in
  `~/.local/state/scry/documents/` and its row already in scry-core's document table, so
  nothing was downloaded and nothing added to a table. The dictionary now names it
  (`documents`, variant `6845`) and declares twelve ranges of its capture as the register file's
  programming model (lines 561-565, 637-694, 865-870, 872-887, 903-928, in twelve ranges).
- Tandy 1000 SL Technical Reference: already in the package's document table. Its lines
  832-843 (the palette's address register and remapping) were added to the dictionary's
  `official` ranges.
- No NEEDS-OCR: both captures have a text layer and were quoted from it.
