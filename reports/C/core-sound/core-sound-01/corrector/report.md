SLICE: core-sound-01 (lane core-sound), dictionaries ymopl-device, ym3812 and ymf262.

FIXED: 31 of the 31 lines of `reader.tsv` that were not `ok`. The list is in `corrector/corrections.tsv`.

KEPT: 0. Every complaint was right, so nothing was kept.

Fixes by kind:
- **Missing constants, accessors and `!masked` tests (21 lines):** I added the region and cited the line that shows the bit. Examples are `STATUS_TIMERA`/`STATUS_TIMERB`/`STATUS_IRQ` (ymfm_opl.h 135, 136, 138), the `m_irq_mask` initializer (ipp 1185), `waveform_enable` (opl.h 203), `fnum` and `block` (opl.cpp 354 and 364), dbopl.cpp 342, 343 and 1130, and adlib.h 70-71. This works because the tool lists a constant or initializer line as a `list` item once its lines are a region. The `agrees` check rejected a bare constant line before that.
- **Sentences trimmed to their lines (8 lines):**
  - ymf262 0x01 row 101: the negation is gone.
  - ymf262 0x02 and 0x03 row 101: the period arithmetic is now exactly what the cited expressions give.
  - ym3812 0x20..0x35 row 1: "per slot" and the AM/VIB/EG-TYP/KSR list are dropped.
  - ym3812 0x20..0x35 row 6: now reads "connecting sound", the capture's word.
  - ym3812 0x80..0x95 row 3: line 449, the heading that names Release Rate, joins the quote, and its `key` closure is removed.
  - ym3812 0xE0..0xF5 row 3: "of each slot" is dropped.
  - chip:device:ym3812 row 104: the quote is widened to the port test.
- **Class changed (2 lines):** ymf262 0x02 and 0x03 row 103 went from `absent` to `differs`.

I also looked again at the other `agrees`, `unfollowed` and negations of the slice for the same slips (bit identity, "per slot", unsupported negations) and found nothing more to change.

CHECK (`rows check --partial`, exit codes read directly, not through a pipe):
- ymopl-device: 0
- ym3812: 0
- ymf262: 0

I regenerated `review-ymopl-device.txt`, `review-ym3812.txt` and `review-ymf262.txt` in the slice folder. The callee table is unchanged.

ALSO CHANGED: nothing outside the reader's 31 lines. Only the entries named in `entries.tsv` were touched (ym3812: 0x04, 0x20..0x35, 0x80..0x95, 0xA0..0xA8, 0xB0..0xB8, 0xE0..0xF5; ymf262: 0x01 to 0x04, plus the two device entries).

QUESTIONS:
- ymf262 0x02/0x03 row 3 (MAME), and the same line in ymopl-device: the MAME `agrees` now shows the timer flag being set, the mask and the IRQ state. It does not show the `/IRQ` pin itself. That output goes through `ymfm_update_irq` (ipp 1550), which the callee table marks `engine`, and an `agrees` cannot cite a call the table does not follow. A reader may still call that part unproved. The only remedy is to change the callee decision, which I did not do.
- ym3812 0x04 row 7, DOSBox-X: I cited only the `if/else` lines (1061-1064), not the body of the `else` branch. Citing the body would need the bodies of the `SetMask`, `Start` and `Stop` calls and would pass the 6-place limit.