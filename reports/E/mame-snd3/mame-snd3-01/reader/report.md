SLICE mame-snd3-01 (ym2608, 22 entries). I read 120 rows (109 `doc` rows and 11 `mame` notes) and 56 closures (all `agrees`, no `unfollowed`). Verdicts total 176, one per row and per closure.

| Verdict | Count |
|---|---|
| ok | 160 |
| over | 11 |
| agrees-no | 3 |
| vs | 2 |
| wrong | 0 |
| party | 0 |
| unfollowed-no | 0 |
| unreadable | 0 |

I wrote `reader.tsv` and `times.tsv` in the reader folder. I did not run `rows check` or open the writer's report, counts or audit.

Every row that is not `ok`, as dictionary, entry, row, verdict, evidence:

- ym2608, `0x07`, row 3, `over`. It names channels C, B, A, but its quoted lines 1036-1037 do not. True around: `YM2608.raw.txt:1032-1033`.
- ym2608, `0x07`, row 4, `over`. Same fault, quoted lines 1038-1039. True around: `YM2608.raw.txt:1032-1033`.
- ym2608, `0x0E..0x0F`, row 4, `over`. It says the table disagrees with the heading `$0E`/`$0F`, but the quoted lines 1098-1100 do not hold the heading. True around: `YM2608.raw.txt:1094`.
- ym2608, `0x11`, row 3, `over`. It says the paragraph above gives -47.25 dB, but the quoted line 1141 only says -47.5 db. True around: `YM2608.raw.txt:1137`.
- ym2608, `0x11`, `note mame 101`, `over`. Lines 226 and 229-230 show `vol >= 63` returning, and the arithmetic RTL 0 → 0x3F → 63 holds. They do not show that the function adds to the outputs or that the tone is silent. True around: `ymfm_adpcm.cpp:228` and `242-245`.
- ym2608, `0x18..0x1D`, `note mame 102`, `over`. The lines show `m_regdata[0x08..0x0d] = 0xdf`, not that these are `$18`-`$1D`. True around: `ymfm_opn.cpp:1189` (`m_address & 0x0f`).
- ym2608, `0x27`, row 3, `over`. The "B and A in the capture's table order" part needs the table, not the quoted 966-968. True around: `YM2608.raw.txt:963-965`.
- ym2608, `0x27`, row 6, `over`. The quoted line 977 is only "to 0 at the same time"; what is cleared (D5 and D4) is in line 976. True around: `YM2608.raw.txt:976-977`.
- ym2608, `0x27`, row 7, `over`. Normal, CSM and effect sound are named in lines 982-993, not in the quoted 979-981. True around: `YM2608.raw.txt:979-993`.
- ym2608, `0x28`, row 1, `over`. "Key assign of each channel" is line 477 and "four slots" is 481-484. The quoted 476 and 479-480 hold only `Key on/off: $28` and `$28 SLOT / CH`. True around: `YM2608.raw.txt:477-484`.
- ym2608, `0x2D`, row 2, `over`. "`$2D` to `$2F`" is the section title at line 510, and "address alone" is not in the quoted 512-513. True around: `YM2608.raw.txt:510-513`.
- ym2608, `0x0E..0x0F`, `note mame 101`, `vs`. This `differs` shows no difference. The write callback on each write in output mode (`ymfm_ssg.cpp:273-276`, `ymfm_mame.h:129-134`) does not contradict row 6 (keeps outputting what was written). "Stores the byte" is also not in those lines. True around: `ymfm_ssg.cpp:266`.
- ym2608, `0x29`, `note mame 101`, `vs`. The branch at `ymfm_opn.cpp:1191-1196` stores the byte and sets the mask. The sentence states no departure from row 2 (SCH sets the channel count). Nothing in the branch does row 2, so the class is `absent`, not `differs`.
- ym2608, `0x08..0x0A`, `agrees mame 3`, `agrees-no`. The lines show bit 4 choosing `envelope_volume` (`ymfm_ssg.cpp:215-216`) or `amplitude*2` (222). They do not show that D3-D0 are the amplitude bits. That is `ymfm_ssg.h:139`, cited only in the row 4 closure.
- ym2608, `0x27`, `agrees mame 11`, `agrees-no`. Lines 1510-1513 set the flag on expiry. The IRQ part does more than the row says: line 1540 gates it with `m_irq_mask` and `~status_mask`. The lines also skip the step from `set_reset_status` to `engine_check_interrupts` (`ymfm_fm.h:385-388`).
- ym2608, `0x29`, `agrees mame 5`, `agrees-no`. The mask is `m_irq_enable & ~m_flag_control & 0x1f` (`ymfm_opn.cpp:1195`), and `m_flag_control` starts at 0x1c (`ymfm_opn.cpp:1012`). At reset only D1-D0 can raise the IRQ, while the row says each bit of D4-D0 does. The `extra` note for the gating is missing.