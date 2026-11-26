# cms slice dx-g7-gameblaster-01

## Entries

- Written: 9 of 9 listed keys.
  `gameblaster:register:0x00`, `0x01`, `0x02`, `0x03`, `0x04`, `0x06`, `0x07`, `0x0A`, `0x0B`.
- Not written: none.
- `merged.tsv`: not written. No listed key is covered by a ranged entry: each key has its own entry.

## Rows

| Party | Rows |
|---|---|
| `doc` | 11 |
| `dosbox-x` | 12 (all `extra` notes) |

Doc rows by subject: 6 `is`, 5 `write`.

## Verdicts

| Class | Count |
|---|---|
| `agrees` | 5 doc rows, 17 cited places |
| `differs` | 0 |
| `absent` | 0 |
| `unfollowed` | 0 |
| `extra` notes | 12 |

The five doc rows owing a verdict are the `write` row of each of the four SAA1099 port entries and
the second `write` row of `0x02`; each is closed by DOSBox-X's case in `gameblaster.cpp` plus the
selected-register store/use in `mame/saa1099.cpp`. The `write only` row of `0x02` also cites the
detection read handler (`gameblaster.cpp:106-117`) and its installation over the port range
(`:137-141`), because the write path alone cannot show that reads never reach the chip.

## Emulator code

- The four SAA1099 ports: `write_cms` cases 0 to 3, and `saa1099_device::data_w`/`control_w`.
- The detection ports: `write_cms_detect` cases 0x6/0x7 and `read_cms_detect` cases 0x4/0xA/0xB,
  installed only under `sbtype=gb`.

## Callees

None added or changed. The code regions are line sections (as the core chips dictionaries do for
DOSBox-X's MAME-derived sources), so the calls inside them are list items and the callee table is
not consulted.

## Documents

- Used: `SAA1099.raw.txt` (Philips SAA1099 data sheet 493200), already in scry-core's document
  table; lines 114-115, 207-213, 339-343, 369-370 declared as the programming model.
- Found and added: none.
- Missing: no Creative Labs document for the Game Blaster detection ports. Searched MAME's source
  header, Creative's site, bitsavers (mirror), archive.org's texts, and datasheet indexes; the five
  detection entries are `source: emulator` with `searched` filled.
- `NEEDS-OCR`: none.
