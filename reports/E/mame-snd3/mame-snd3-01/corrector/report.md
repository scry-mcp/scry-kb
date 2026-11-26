SLICE
mame-snd3-01 (dictionary ym2608, 22 entries)

FIXED (16, all that the reader marked other than `ok`)
- `0x07` rows 3 and 4: added the table lines 1032-1033 (the channel order C, B, A) to the quotes.
- `0x08..0x0A` agrees on row 3: now cites `ymfm_ssg.h` 138-139, where bit 4 and the amplitude bits are read. Row 4's closure points to the same place.
- `0x0E..0x0F` row 4: added the heading line 1094 to the quote.
- `0x0E..0x0F` note 101: a callback on each output write contradicts nothing in row 6, so the reader was right. It is now `absent` and cites the whole write chain (`ymfm_ssg.cpp` 268-276), which has no case for 0x07, so a switch to input calls no handler. "Stores the byte" is dropped.
- `0x11` row 3: quotes now 1137-1138 and 1141. The text says the sentence above gives the range -47.25 to 0 dB and that the capture reads "-47.25-OdB".
- `0x11` note 101: added `ymfm_adpcm.cpp` 242-245, so the lines show the outputs being added to after the early return. "The tone is silent" is dropped.
- `0x18..0x1D` note 102: added `ymfm_opn.cpp` 1186-1190 for the address mapping, and the registers are named in hex.
- `0x27` row 3: added the table lines 963-965.
- `0x27` row 6: quote widened to 976-977.
- `0x27` row 7: quotes now 979-983 and 991, where the three modes are named.
- `0x27` agrees on row 11: split into two rows (see ALSO CHANGED).
- `0x28` row 1: quotes now 476-477 and 479-484.
- `0x29` note 101: re-classed `absent`. The whole branch 1191-1196 does nothing with D7 (SCH).
- `0x29` agrees on row 5: kept, and added `extra` note 102. `m_flag_control` starts at 0x1c and is cleared from the IRQ mask, so at reset only D1 and D0 can raise the IRQ.
- `0x2D` row 2: the text now says only what lines 510 and 512-513 hold.

KEPT (0)

CHECK
- `rows check --partial` for ym2608: exit 0, "TOTAL entries 22, items 746, open 0, faults 0".
- I ran it after the last edit and `rows quote --stamp` stamped nothing new.

ALSO CHANGED (rows no reader refuted)
- `0x27` row 11 now says only that the flag is set (closure 1510-1513 plus `ymfm_fm.h` 385-387, region added). The IRQ half became new doc row 13 with a `differs` note 102 citing 1540-1550 and `ymfm_mame.h` 97-100, because the IRQ is gated by `m_irq_mask` and the register status mask.
- `0x0E..0x0F`: region 273-276 widened to 268-276. Lines 268-270 are closed `parent` (owner `0x0D`, which holds them) and line 272 `structure`, so the whole chain can be cited.
- `0x2D`: removed the `key` closure on line 510, since row 2 now quotes it.
- `0x08..0x0A`: regions 138 and 139 merged into 138-139.
- `0x11` and `0x27`: regions added for the new citations.
- `0x29`: region 1011 widened to 1011-1012.
- I re-read the other `agrees`, `unfollowed` and negations of the slice. I found no other row of the same kinds (missing accessor line, code doing more than the row says).

QUESTIONS
- The `extra` note 0x29 row 102 holds only while no entry of the dictionary covers the flag-control register (capture lines 1376 onward, outside the declared official ranges). If a later slice adds it, that note must become `differs` or `absent`.

Files are in the slice folder. `review-ym2608.txt` is regenerated, and `corrector/` holds `corrections.tsv` and my before and after copies of the dictionary. I did not change `callees.json`.