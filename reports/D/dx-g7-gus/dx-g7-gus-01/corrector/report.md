**SLICE** — dx-g7-gus-01, dictionary `gus` (28 entries, all in `entries.tsv`). Dictionary edited: `pkg/knowledge_rows/gus.json`. `callees.json` was not touched.

**FIXED** — 5

1. `0x10C..0x10F` row P (`over`): the quote 1461-1470 showed only the install at `addr`. It now cites gus.cpp 1898-1900 (the UltraMax control register computes the base and calls `gus_max_map_codec`) plus 1465-1471 (that function installs the handlers at `addr`).
2. `0x10C..0x10F` `agrees dosbox-x 3` (`agrees-no`): added extra note 5 over 1440-1447 — a write is dropped while the codec is disabled, and a sample-rate change retunes the mixer channel.
3. `0x00` row 1 (`over`): declared 1067-1071 as programming model, added them to the entry's region and to the row's quotes (1067 supplies the voice, 1071 supplies the 8-bit width and the name); the sentence now says "of a voice".
4. `0x01` row 1 (`over`): declared 1073 and added it to the region and the row's quotes ("1 81 16 Frequency Control"); trimmed "of the voice", which no line inside this entry can carry.
5. `0x01` row 3 (`wrong`): the sentence now keeps line 1157's own words — "less than 0" and "added to (or subtracted from)".

**KEPT** — 0.

**CHECK** — `gus`: `rows check --partial` → exit 0. `TOTAL entries 28, items 604, open 0, faults 0`; `official lines 274, owned by an entry 236, closed in the dictionary 38, owned by none 0`. `rows review` → exit 0, regenerated in the slice folder.

**ALSO CHANGED** — three rows no reader refuted; they are the same slip the reader's `agrees-no` names, and they sit in the 19 entries the reader did not open (its list had 9):

- `0x20B` row 2: the `agrees` over 1754-1762 also stored bit 7 (`nmiEnable`), which the document reserves (line 1507), and line 838 raises an NMI from it. The verdict is now a `differs` on row 2 whose sentence keeps the agreeing half (bits 2-0 and 5-3 select the IRQs as documented).
- `0x301` row 3: the `agrees` over 1561-1564 also cleared the receive-full status bit and re-ran `GUS_MidiCheckIRQ`; added extra note Z over 1562-1563.
- `0x303` row 2: the `agrees` over 1857-1860 also cleared `gRegData`; added extra note Y over line 1859.

**QUESTIONS** — None about the check. One for the lane: the reader judged 9 of the 28 entries, so the three corrections above have no reader verdict yet; the same `agrees`-does-more shape may survive in entries I did not open.