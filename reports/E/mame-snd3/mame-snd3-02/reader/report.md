SLICE mame-snd3-02 (dictionary ym2608, MAME only): 22 entries read, 58 verdicts written to `reader/reader.tsv`, start and end times in `reader/times.tsv`. I changed nothing else and ran no tests.

- **Rows read:** 16, all MAME notes.
- **Closures read:** 42 `agrees`, plus 15 closed-as-layout/see-also lines. There were no `unfollowed` closures.
- **Verdicts:** 44 `ok`, 6 `over`, 4 `agrees-no`, 3 `wrong`, 1 `vs`. There were no `party` or `unreadable`.

Every line that is not `ok` (dictionary ym2608, entry id, row, verdict, evidence):

- `ym2608:register:0x30..0x3F`, agrees 2: `agrees-no`. Lines 1216 and 1253 show the bank bit and the FM write, but not that A1 selects it. The `offset & 3` dispatch is at `ymfm_opn.cpp` 1266-1283 and is not cited.
- `ym2608:register:0x30..0x3F`, agrees 8: `agrees-no`. Lines 192-193 show the index `detune & 3` and the sign flip on bit 2. The values 0, 1, 2, 3 and the 0 for detune 4 come from the `s_detune_adjustment` table, which is not cited (true around: `ymfm_fm.ipp` 177-185).
- `ym2608:register:0x50..0x5F`, note 101: `over`. "Adds" is not in lines 338-342, which only pass `ksrval` to `effective_rate` (true around: `ymfm_fm.h` 145-148).
- `ym2608:register:0x100`, note 101: `over`. "D0" is not in the cited lines, which name `resetflag()` (true around: `ymfm_adpcm.h` 277).
- `ym2608:register:0x100`, note 102: `wrong`. Line 630, `if (m_regs.execute())`, takes the branch first, so with D7 set `write_ram` never runs. D5 and D6 are also not mapped in the cited lines (`ymfm_adpcm.h` 273-274).
- `ym2608:register:0x100`, note 103: `wrong`. The `execute()` test sits in the else of `if (m_regs.resetflag())` (`ymfm_adpcm.cpp` 578 versus 593). With D0 set, nothing starts. D7 is also not mapped (`ymfm_adpcm.h` 272).
- `ym2608:register:0x100`, note 104: `wrong`. The first half has the same D0 problem (578 versus 593). The second half (630-635) is shown, but D5 and D6 are not mapped (`ymfm_adpcm.h` 273-274).
- `ym2608:register:0x100`, agrees 1: `agrees-no`. The effect lines are right (1216, 1231-1248), but A1 is never shown. The dispatch at `ymfm_opn.cpp` 1266-1283 is not cited.
- `ym2608:register:0x101`, note 101: `over`. "D0" and "D1" are not in the cited lines, which name `rom_ram()` and `dram_8bit()` (true around: `ymfm_adpcm.h` 282-283).
- `ym2608:register:0x101`, note 102: `over`. "D2" is not in the lines (`ymfm_adpcm.h` 281). "The cited lines start no conversion" is a negation that no line shows. By grep, `dac_enable()` is used only at `ymfm_adpcm.cpp` 611 and `start_conversion()` never.
- `ym2608:register:0x102..0x103`, agrees 5: `agrees-no`. The shift of 2 (661-668) is shown. What is missing is that one step of `m_curaddress` is one byte, which is what makes 4 bytes. That is the `+1` at `ymfm_adpcm.cpp` 704 and the byte read in `request_data`, neither cited here.
- `ym2608:register:0x106..0x107`, note 101: `vs`. The sentence shows no difference from row 1, only that the prescale appears in a log line. The departure is that `prescale()` feeds nothing else and the rate comes from `delta_n` at `ymfm_adpcm.cpp` 459 (true around: `prescale()` is used only at 618).
- `ym2608:register:0x108:read`, note 101: `over`. D7, D6 and D5 are not in the cited lines, which name `execute()`, `record()` and `external()` (`ymfm_adpcm.h` 272-274).
- `ym2608:register:0x108:write`, note 101: `over`. D5 and D6 are not in the cited lines (`ymfm_adpcm.h` 273-274). "Playing" is `execute()`, which is the D7 bit, not the playing status.

One judgement call: I did not flag `agrees` rows that rely on another row's verdict for the bit-to-name mapping, for example `ym2608:register:0x100` agrees 8 on D4. I flagged notes only where their own sentence names the bit. If readers should be stricter, those `agrees` rows would also become `over`-style findings.