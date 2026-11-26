**SLICE** mame-e2-sound-11 (c140, c219; emulator mame)

**FIXED** 23
- The reader was right on all 23. Every verdict was the same slip: row 1 of each voice-register entry names the register's offset role, and the only lines that fix a field's offset are the `voice_registers` record layout.
- Fix, applied to c140 0x00-0x04 and 0x06-0x0B and c219 0x00-0x04 and 0x06-0x0B, row 1: quote `c140.cpp 57-68` added (the twelve `u8` fields in order: `volume_right` first … `loop_lsb` twelfth). The record base is quote `235` in c140 and `345` in c219 (`&m_REG[i*16]`), added where row 1 did not already cite it; c140 0x06-0x0B and c219 0x06-0x0B already cite the cast at 507 and 603 inside 505-509 and 601-604. The per-sample loop the reader named was added too: `271` for c140 0x02, `381` for c219 0x02.
- c140 0x1FA row 3: quote `121` added (`m_int1_timer = timer_alloc(FUNC(c140_device::int1_on), this)`), which is the binding the reader said was missing between the timer and the callback that asserts the line at 635-638.
- Sentences were not weakened; no row was split. One constraint shaped the fix: `QUOTE_LINES` is 12, so the whole struct (55-70, 16 lines) is refused as a single quote; 57-68 is the twelve fields that carry the offsets, and the cast line names the type.
- `corrector/corrections.tsv`: 23 lines, one per non-ok reader line, all `fixed`, each naming the lines added.

**KEPT** 0

**CHECK**
- c140: `rows check --partial` exit **0** (`TOTAL entries 15, items 71, open 0, faults 0`)
- c219: `rows check --partial` exit **0** (`TOTAL entries 20, items 188, open 0, faults 0`)

**ALSO CHANGED** none. Re-reading every other note with the same complaint in mind (all 102 rows are `extra` notes; the slice has no `agrees` and no `unfollowed`, and one closure, the `dead` one at 618-624): each negation cites a whole body that shows it (`241-242`, `521-525`, `531-532`, `535-541`, `551-556`, the `#if 0` block), and every other register role is fixed by a line already quoted (`(offset & 0xf) == 0x5` at 503, `(offset & 0xf) == 0x5` at 599, the `case` labels of the C140 switch at 531/535/544, the `asic219banks[]` array at 669 with `voice/4` at 674). No row outside the reader's list needed a change.
`review-c140.txt` and `review-c219.txt` regenerated in the slice folder from the corrected dictionaries (`rows review`, exit 0 each).

**QUESTIONS** none.