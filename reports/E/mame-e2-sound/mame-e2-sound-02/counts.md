# Counts, slice mame-e2-sound-02 (x1010-registers)

The list: 8 keys, the eight per-channel control registers of the Seta X1-010, keys 0x00 to
0x07, each a write entry (`x1010:register:0xNN:write`). The dictionary is `source: emulator`:
no maker document exists, and its `searched` (five places, written by the pilot) is unchanged.

Written: all 8 listed entries, plus one reshape of an unlisted entry the split forced.

- 0x00 `status and key on` (7 rows): the status bits 0, 1, 2 and 7, the store, and the
  restart of the sample and envelope positions when bit 0 goes 0 to 1.
- 0x01 `volume or waveform` (4 rows): PCM volumes in nibbles, times VOL_BASE; the waveform
  number.
- 0x02 `frequency or pitch low` (4 rows): PCM frequency in 4.4 fixed point, the divider, the
  `freq == 0` hack with its hedge; the waveform pitch low byte.
- 0x03 `pitch high` (3 rows): the high byte of the 16-bit waveform pitch.
- 0x04 `start or envelope time` (3 rows): PCM sample start; waveform envelope step.
- 0x05 `end or envelope number` (4 rows): PCM sample end and the key-off it triggers;
  waveform envelope number.
- 0x06 and 0x07 `reserved byte 1` / `reserved byte 2` (2 rows each): the spare bytes.
- 0x08..0x7F `other channel registers` (4 rows): the pilot's ranged entry 0x00..0x7F, key
  narrowed because the eight listed keys now own 0x00..0x07; it keeps the write and read
  handlers as regions and the mapping, store, restart and read rows.

Not written: none of the listed keys.

Rows: 33 in the nine entries above, all of party `mame`, all `vs: extra` (an emulator
dictionary has no `doc` row). Quotes: 76, all from `mame:src/devices/sound/x1_010.cpp`.
The two untouched data-area entries add 6 rows (also `mame`); the dictionary totals 39.

Verdicts by class: none. There is no official document, so no `doc` row takes a verdict.

Merged keys: none. This slice splits a range, it does not cover listed keys with one ranged
entry, so `merged.tsv` carries no line.

Callees: added none; changed two. `mame:read` and `mame:write` pointed to
`shared:x1010:register:0x00..0x7F`, an entry this slice narrows to `0x08..0x7F`; they now
name it. Both are still closed by the entry that holds the handler bodies as regions.

Documents: found none, added none, no NEEDS-OCR. The X1-010 is the chip the amendment names
as having no document expected; MAME's own header cites none. The dictionary's five `searched`
lines stand as the pilot wrote them.

Old dictionary: nothing it says is contradicted by the lines. Its ranged entry is reshaped,
not corrected.
