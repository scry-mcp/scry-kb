# mame-snd3-07: the YM2612 registers, second bank and the upper map

## Entries

Listed keys in `entries.tsv`: 19. Entries written: 16, covering all 19.

The 19 keys became 16 entries because three pairs are one row of the data sheet's register
map, and the map row is what the document gives them (recorded in `merged.tsv`):

- `0xA0..0xA3` and `0xA4..0xA7` -> entry `0xA0..0xA7`, from map row `$A0~$A6` (line 405),
  named F-Number/BLOCK (line 234); MAME holds the pair as one value,
  `ch_block_freq = word(0xa4, ..., 0xa0, ...)`.
- `0xA8..0xAB` and `0xAC..0xAF` -> entry `0xA8..0xAF`, from map row `$A8~$AE` (line 406),
  named F-Number/BLOCK (line 236), the special 3CH mode.
- `0x1A0..0x1A3` and `0x1A4..0x1A7` -> entry `0x1A0..0x1A7`, the same pair in the second bank.

Not written: none.

Entries by source: 6 official (the first bank) and 10 `source: emulator` (the second bank,
`0x130..0x1B7`).

## Rows

55 rows in the 16 entries.

| Party | Rows |
|---|---|
| doc | 13 |
| mame | 42 |

By note class: `extra` 32, `place` 10, no `vs` (doc rows) 13.

Verdicts: one class only, `agrees`; 18 closures over the 6 doc write rows (every doc `is`
row owes none). Quotes: 100.

## Callees

None added or changed. The callee table as the previous slice left it closed every call in
my code; the only local helper followed is the register array store.

## Documents

- Found: none new. The dictionary's document, `YM3438.raw.txt` (Yamaha's YM3438 data sheet,
  OCR, maker-datasheet), was already in `pkg/knowledge_index/datasheets.json` from an earlier
  slice; I extended its declared `official` lines with the map rows and the port table of
  the same capture.
- Missing: none.
- NEEDS-OCR: none.

## The `official` ranges

Before this slice: `209-219`, `239-248`, `394-402`, `409-426` (48 lines, the map's first two
blocks). After: those plus `230-238`, `327-338`, `403-408`, `427-434` (83 lines), so the
register map of `$80` to `$B6` and the bit-name column of the same map are covered; every
declared line is owned by an entry (`official: owned by none 0`).
