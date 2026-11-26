SLICE: mame-e2-video-02, dictionary ppu2c0x (9 entries, 53 rows).

FIXED (4)

- `ppu2c0x:register:0x2002` row 4: added quotes 1277-1279, 1285-1287, 1299-1301 and 1309-1311 beside 1155, so both handlers show `m_toggle` tested and the first-write branch taken after the read clears it.
- `ppu2c0x:register:0x2005` row 1: widened quote 1299 to 1298-1299, so `case PPU_ADDRESS: /* 6 */` shows the register whose toggle is shared.
- `ppu2c0x:register:0x2006` row 1: widened quote 1277 to 1276-1277, so `case PPU_SCROLL: /* 5 */` shows the register whose toggle is shared.
- `ppu2c0x:register:0x2007` row 1: added quotes 1172 and 1179 (`readbyte`) and 1328 (`writebyte`), so the video-memory access the sentence states is cited.

KEPT (0)

CHECK

- ppu2c0x: `rows check --partial` exit 0 (`TOTAL entries 9, items 111, open 0, faults 0`).

ALSO CHANGED

None. I re-read every other `agrees`, `unfollowed` and negation with the reader's complaints in mind; no other row makes a cross-register or memory claim its quotes fail to show.

QUESTIONS

None.