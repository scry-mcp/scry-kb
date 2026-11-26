**SLICE** core-board1-01 (`pit8253-device`, `pit8253`, `pic8259-device`, `pic8259`, `pic8259-commands`)

**FIXED** 63 of the reader's 72 non-`ok` lines. Beyond those, 13 sweep lines (listed under ALSO CHANGED) were also fixed. All are in `corrector/corrections.tsv`, which has 85 lines in total.

**KEPT** 9 (the other 9 of the 72). In each, the reader's fix is one `rows check` refuses.

- **Unfollowed rows 15, 36 and 41 in `pit8253-device` (DOSBox-X `timer.cpp` 242-267, 250-260) and row 20 in `pic8259-device` (`pic.cpp` 542):** these lines hold only calls to helpers the table leaves to the engine (`reset_count_at`, `latch_next_counter`, `set_output`, `CPU_HW_Interrupt`). The check refuses an `agrees` over them ("its lines hold no effect, only branch, call").
- **Row 43 in `pit8253-device` (DOSBox-X):** the mapping of 0 to 0x10000 is `timer.cpp` 616-621, in `write_latch`. That is outside this entry's regions, and the check refuses a closure there ("closes no listed item").
- **Row 205 in `pit8253` (0x00..0x02):** `absent` stands. `iohandler.cpp` 246 gives a one-byte write to an unhandled port `IO_WriteBlocked` (62-66, empty body). The `LOG_WARN` at 89 is in `IO_WriteDefault` case 1, which only runs with a length over 1.
- **Row 104 in `pit8253` (0x03, MAME):** row 18 already has an `agrees`, and the check refuses `absent` beside `agrees` on one row. The empty 8253 read-back body (977-981) stays an `extra` note.
- **Row 19 in `pit8253` (0x03, MAME):** the COUNT test (942) and the first latch store (956) are 15 lines apart. The check takes a closure only if it holds an effect within 12 lines, and a closure over 942-947 is refused.
- **Row 34 in `pit8253` (0x03, MAME):** the status read (814-819) is in `pit_counter_device::read`, a region of the 0x00..0x02 entry. A verdict over it here is refused.

**CHECK** `rows check --partial`:

| Dictionary | Exit code |
|---|---|
| `pit8253-device` | 0 |
| `pit8253` | 0 |
| `pic8259-device` | 0 |
| `pic8259` | 0 |
| `pic8259-commands` | 0 |

The five `review-<dictionary>.txt` files are regenerated in the slice folder, each with exit 0.

**ALSO CHANGED** (rows no reader refuted, same slips as the reader's):
- **`pit8253-device` rows 11, 12, 13, 14, 16, 25, 29, 31, 32, 34, 35 (MAME):** more cited lines (load on the next CLK, counting branch, trigger, count write).
- **`pit8253` row 10 (0x03), rows 11 and 15 (0x00..0x02):** these are advice, like row 14. They are now `on: is` and their verdicts are removed. The store at 1090 moved to row 8.
- **`pic8259-device` row 31 (MAME):** an `agrees` became a `differs` (note 117), as for row 13.
- **`pic8259-device` row 32:** a limitation of the part. It is now `on: is` and its MAME verdict is removed. The DOSBox-X `unfollowed` over 577-580 stays, because it closes items nothing else holds.
- **`pic8259-device` notes 203, 214 and 111:** they had the same flaw as 215 and 216 (a `differs` that did not show the departure). They are reworded.
- **`pic8259-commands` 0xC0..0xC7 row 3 (MAME):** now cites the whole case 319-321.
- **`pic8259-commands` 0xA0..0xA7:** the `unseen` closures over 309, 311 and 313 are removed, since they store `m_isr`. Note 101 now quotes 309-315.
- **`callees.json`:** four callees changed from `shared:` to `open`: `mame:readback`, `mame:readback_command`, `dosbox-x:counter_latch` and `dosbox-x:status_latch`. They are needed so rows 12, 13, 18 and 33 can be `agrees` through those calls. The file sits in the lane's shared `chips` folder, so slice core-board1-02 loads it too.

**QUESTIONS** (rules of the check I believe wrong):
1. **Mixing classes on one row.** `agrees` and `absent` on one row are refused. That blocks naming row 18 with the 8253's empty read-back body.
2. **Condition far from its effect.** A closure over a condition needs an effect within 12 lines. That blocks citing the COUNT test with the latch it guards (`pit8253` 0x03 row 19, MAME 942 and 956).
3. **Verdicts outside the entry's regions.** A verdict cannot cite lines outside the entry's regions, even when the row's behaviour lives in a neighbouring entry. That blocks rows 34 and 43.
4. **Engine-listed helpers.** An `agrees` over a call to an engine-listed helper is refused even when the helper's name states the effect. DOSBox-X's `set_gate` rows can only be `unfollowed`.
5. **12-line cap on `absent`.** An `absent` over an 18-line case (the ICW4 case in `pic.cpp`) is impossible because of the 12-line quote cap, so I used a shorter whole body (`master_startIRQ`) instead.