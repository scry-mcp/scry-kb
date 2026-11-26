SLICE: dx-g10-vga_tseng-01

FIXED: 14

- `0x31` row 1 — added the ET4000 read handler (cpp 209-214) so the sentence's "write and read handlers" is cited.
- `0x34` row 4 — added datasheet 5566-5567 (with its official range), where bit 2 is said to put all output pins in tri-state.
- `0x06` row 5 — added cpp 255 and 830, the two read handlers the "read back" half needs.
- `0x07` row 5 — added datasheet 6019-6021 (with its official range), where bit 6 divides MCLK and bit 7 gives VGA rather than EGA.
- `0x07` rows 6, 7, 8 — added cpp 256 and 831, the two read handlers.
- `0x3C6` row 4 — added cpp 552-563, the read handlers of 3C7-9 that also clear the HiColor command mode.
- `0x3C9` rows 2, 3 — trimmed to the name and RW mark the only line gives ("A write goes to the PEL data register at port hex 03C9." / "A read comes from the PEL data register at port hex 03C9."); the capture states no "next color value".
- `0x3F` row 1 — added cpp 221, the read handler's restore.
- `0x23` row 1 — added cpp 804, the read handler's restore.
- `0x24` row 1 — added cpp 757 (write case's store) and 805 (read handler's restore).
- `0x25` row 1 — added cpp 806, the read handler's restore.

KEPT: 0

CHECK:
- vga_tseng.json `rows check --partial`: exit 0 (22 entries, 385 items, 0 open, 0 faults; official lines 213, all owned).

ALSO CHANGED: none outside the reader's rows. I re-read every `agrees`, `unfollowed` and negation with the reader's complaint in mind; the repeated slip (a sentence naming both handlers while quoting only the write case) appeared only in the rows above. Two official ranges were extended (5566-5567, 6019-6021) as part of the two doc-row fixes; no other row was touched.

QUESTIONS: none.