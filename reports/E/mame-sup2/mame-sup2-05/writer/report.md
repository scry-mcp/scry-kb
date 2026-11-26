All dictionaries close green. Final report:

---

**SLICE**: mame-sup2-05 (lane mame-sup2, MAME's Z80 SCC family).

**WRITTEN**: 33 entries, all of the slice's list.
- `z80scc` (11): `z80scc:register:0x0B:write`, `0x0C:write`, `0x0D:write`, `0x0E:write`, `0x0F:write`, `0x10:write` (WR7 prime), `0x0B:read`, `0x0C:read`, `0x0D:read`, `0x0E:read`, `0x0F:read` (RR11..RR15).
- `z80scc-ports` (15, new file): `0x100:read/write`, `0x101:read/write`, `0x102:read/write`, `0x103:read/write`, `0x104:read/write`, `0x105:read/write`, `0x106:read/write`, `0x107:read`.
- `z80scc-commands` (7, new file): `0x00..0x3F`, `0x40..0x7F`, `0x80..0xBF`, `0xC0..0xFF`, `0x100`, `0x108`, `0x110`.

**NOT WRITTEN**: none.

**CHECK** (after the read-only `opt-postwork-auditor` audit and the fixes its findings required; `rows quote --stamp` run before each):
- `z80scc.json` `--partial`: exit 0, "TOTAL entries 22, items 1636, open 0, faults 0".
- `z80scc-ports.json` `--partial`: exit 0, "TOTAL entries 15, items 192, open 0, faults 0"; also without `--partial`: exit 0.
- `z80scc-commands.json` `--partial`: exit 0, "TOTAL entries 7, items 85, open 0, faults 0".

**DOCUMENTS**: `SCC-UserManual-1992.raw.txt` was already in the lane's document table (class maker-guide, text ocr, captured with `pdftotext -raw`); nothing was found, added or left for OCR. The scan's doubtful glyphs are handled in the rows or noted there (SR for BRG in Tables 5-8/5-9, flattened formula in 5.2.14).

**OLD ENTRY WRONG** (the lines contradict the old dictionary):
1. `z80scc` 0x10 WR7 prime, old `behaviour`: puts the transmit FIFO interrupt level in bit 2. The manual puts it in D5 (line 7111); MAME's `WR7P_TX_FIFO_EMPTY` is `0x04`, which the old entry followed.
2. `z80scc` 0x0F WR15, old `behaviour`: "Bits 6-7 are unused" and "bit 2 gates the extended reads". Manual 7758-7807 gives D7 Break/Abort IE, D6 Tx Underrun/EOM IE, D2 Status FIFO enable; the extended reads are WR7' D6 (7103-7110).
3. `z80scc` 0x0B read RR11, old `behaviour`: extended read needs "WR15 bit 2 and WR7 prime bit 6". Manual 8276-8279 and 7103-7110 tie it to WR7' D6 alone.
4. `z80scc` 0x0B write WR11, old `behaviour`: bit 7 "only logged". The code reads it at line 2683 to gate the /SYNC status handling.

**QUESTIONS**:
- The check lets an `agrees` cite only lines the lister reads inside the entry's regions; a store made elsewhere (a reset or the constructor) is invisible unless that code line is declared as an extra "lines" region of the entry. This blocked RR12 (m_wr12 written at 2163 and zeroed at 1023); I declared those code lines as regions. Is that the intended shape, or should a verdict be able to cite any line of its party?
- Related: a member zeroed only in the constructor has no entry that can own it, so a `parent` closure cannot be written for the `state` item; making the constructor line a region of each read entry was the only way past it.

**CALLEES** (7 decisions added, none changed):
`mame:update_extint` engine; `mame:src/devices/machine/z80scc.cpp control_read` engine; `… control_write` engine; `… scc_register_read` engine; `… scc_register_write` engine; `… z80daisy_irq_ack` engine; `… update_baudtimer` engine. The six file-specific decisions leave the global `open` for z80sio intact; all other dictionaries in the lane still check at exit 0.