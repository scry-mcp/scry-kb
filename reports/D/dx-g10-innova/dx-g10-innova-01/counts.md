# innova, slice dx-g10-innova-01

## Entries written: 13, covering the 28 listed keys 0x00-0x1B

| entry key | name | listed keys it covers |
|---|---|---|
| `0x00..0x01` | voice 1 frequency | 0x00, 0x01 |
| `0x02..0x03` | voice 1 pulse width | 0x02, 0x03 |
| `0x04` | voice 1 control | 0x04 |
| `0x05` | voice 1 attack and decay | 0x05 |
| `0x06` | voice 1 sustain/release | 0x06 |
| `0x07..0x0D` | voice 2 registers | 0x07-0x0D |
| `0x0E..0x14` | voice 3 registers | 0x0E-0x14 |
| `0x15..0x16` | filter cutoff | 0x15, 0x16 |
| `0x17` | filter resonance/routing | 0x17 |
| `0x18` | filter mode and volume | 0x18 |
| `0x19` | POTX | 0x19 |
| `0x1A` | POTY | 0x1A |
| `0x1B` | oscillator 3 output | 0x1B |

`merged.tsv` carries the 20 listed keys whose covering entry is a range. The eight single-key
entries (`0x04`, `0x05`, `0x06`, `0x17`, `0x18`, `0x19`, `0x1A`, `0x1B`) carry their own key.

## Entries not written: none of this slice

Registers `0x1C`-`0x1F` belong to slice dx-g10-innova-02 and are not declared here.

## Rows by party

- `doc` (the MOS 6581 manual): 41
- `dosbox-x`: 28
- total: 69, with 85 quotes

Of the `doc` rows, 16 are `on: is` (identity or advice to the programmer) and owe no verdict.

## Verdicts by class

- `agrees`: 23 verdicts, carried by 62 closures (a verdict cites several places: the
  `SID2::write` case, the reSID writer body, and the envelope or filter store)
- `differs` notes: 2 (POTX and POTY: `Potentiometer::readPOT` returns 0xff always)
- `absent`: 0
- `unfollowed`: 0

Emulator notes beyond the verdicts: 26 `extra` (two per entry: the InnovA handler's mixer
bookkeeping, and the read handler handing the offset to the SID).

## Callees added (19 decisions)

`open`: `src/hardware/innova.cpp write`; `writeFREQ_LO`, `writeFREQ_HI`, `writePW_LO`,
`writePW_HI`, `writeCONTROL_REG`, `writeATTACK_DECAY`, `writeSUSTAIN_RELEASE`, `writeFC_LO`,
`writeFC_HI`, `writeRES_FILT`, `writeMODE_VOL`, `readPOT`, `readOSC` (17 with the two below).

`engine`: `src/hardware/innova.cpp read`, `Enable` (the mixer channel), `set_w0`, `set_Q`
(the filter's coefficients), `output` (the waveform output of reSID).

No decision already in the table was changed.

## Documents

- Found: the MOS Technology 6581 Sound Interface Device (SID) preliminary datasheet, October
  1982, with a text layer. PDF and `pdftotext -raw` capture kept in
  `~/.local/state/scry/documents/` as `MOS6581.pdf` and `MOS6581.raw.txt`.
- Added to the document table of the lane (`pkg/knowledge_index/datasheets.json`).
- NEEDS-OCR: none.

## Regions

112 regions: 24 document ranges (the manual's register descriptions and the legible part of
Table 1), and 88 emulator regions (`innova.cpp`'s two handlers, the `SID2::write` and
`SID2::read` cases, and the reSID writer bodies).
