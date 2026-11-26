SLICE mame-snd1-03

Rows read: 80. Closures read: 34, all `agrees`; there were no `unfollowed` closures. I read the 9 `doc` rows of datasheet quotes of `chip:device:ym3526` and all 12 register entries of `ym3526`.

Verdicts (114 judged lines): 106 `ok`, 7 `over`, 1 `agrees-no`. There were no `wrong`, `vs`, `party`, `unfollowed-no` or `unreadable`.

Lines that are not `ok`:
- `ym3526-device` `chip:device:ym3526` row 102, `over`: lines 802 and 818 show only `set_busy_end(12 * ...)` and `set_busy_end(84 * ...)`. They don't show which is the address write and which the data write, nor the unit "in clocks". True around: `3rdparty/ymfm/src/ymfm_opl.cpp:796-821` and `ymfm.h:546`.
- `ym3526-device` `chip:device:ym3526` row 103, `over`: line 1229 is `write(RegisterType::REG_MODE, 0)` and gives no value for `REG_MODE`, so "mode register 0x04" is not shown. True around: `ymfm_opl.h:129`.
- `ym3526` `ym3526:register:0x01` row 101, `over`: "returns 0 for this chip revision" needs `IsOpl2 = (Revision == 2)` and the `: 0` arm of `op_waveform`. Neither is in the quoted lines, and line 246 is cut before the `: 0` arm. True around: `ymfm_opl.h:116-118,246`.
- `ym3526` `ym3526:register:0x02` row 101, `over`: "in clocks" is not in lines 1480 and 1486. True around: `ymfm.h:546` (`duration_in_clocks`).
- `ym3526` `ym3526:register:0x03` row 101, `over`: same unit gap as `0x02` row 101. True around: `ymfm.h:546`.
- `ym3526` `ym3526:register:0x04` row 102, `over`: "in order with the timers" is the comment at `ymfm_fm.ipp:1402-1403`, outside the quoted 1405-1408. True around: `ymfm_fm.ipp:1402-1408`.
- `ym3526` `ym3526:register:0xA0..0xA8` row 101, `over`: lines 225 and 354 show 5 bits from `0xb0` plus 8 from `0xa0` and a 10-bit field at bit 0. Which 2 bits come from `0xb0` is not shown, because the block sits at bits 10-12. True around: `ymfm_opl.cpp:289-294,364`.
- `ym3526` `ym3526:register:0xA0..0xA8` `agrees mame 2`, `agrees-no`: the cited lines 203 (store), 225 (accessor) and 368 (return of `phase_step * multiple`) never show the F-number reaching the phase step. That use is at `ymfm_opl.cpp:354-365`.

Output: `reader.tsv` and `times.tsv` are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd1/mame-snd1-03/reader`. The folder also holds `stderr.log` and `stream.jsonl`, which I didn't write.