SLICE mame-sup1-02 (lane mame-sup1). Files written: `reader/reader.tsv` and `reader/times.tsv`.

**Read**
- Rows: 194, covering the `doc` rows and the emulator notes.
- Closures: 186, of which 83 are `agrees`/`unfollowed` verdicts and 103 are `closed` lines.
- Entries: the 22 in `entries.tsv`, which are 2 of `i8251-commands`, and every entry of `6821pia-device`, `pia6821`, `6850acia-device`, `acia6850`, `mc68681-device` and `mc68681`. Entries are labelled with their `:read` or `:write` suffix, because several share one key (for example `pia6821:register:0x00`).

**Verdicts**
- Rows: 154 `ok`, 35 `over`, 3 `wrong`, 2 `vs`.
- Closures: 180 `ok`, 5 `agrees-no`, 1 `unfollowed-no`.
- None of `party` or `unreadable`.

**Recurring patterns behind the `over` rows**
- **Table lines without their header:** a sentence names `RS4-RS1` or `RS1 RS0` and read or write, but the quoted table row does not show them (true around the header, one or two lines above). Rows: `mc68681` 0x00 read 1, 0x01 read 1 and 3, 0x02 read 2; `pia6821` 0x00 read 2, 0x01 read 4, 0x02 read 3 and 6, 0x03 read 2 and 5.
- **Subject on the next line:** the quote is a mid-sentence fragment and the subject sits in the neighbouring line. Rows: `pia6821-device` 12; `pia6821` 0x01 write 4, 0x02 read 1 and 4, 0x03 write 3, 0x00 read 6; `acia6850` 0x00 write 4, 0x01 read 4 and 5.
- **Hidden condition:** the quote begins at a brace, so the `else` or the enclosing test is not shown. Rows: `pia6821` 0x00 read 105, 0x02 write 104, 0x03 write 103.
- **Accessor or constant number:** a bit number appears in the sentence but only through an accessor such as `strobe_e_reset`. Rows: `pia6821` 0x00 read 106, 0x02 write 102, 0x03 write 101 and 104, 0x01 write 102; `mc68681` 0x00 write 101.

**Every line that is not `ok`** (the full lines with evidence are in `reader.tsv`):

- `i8251-commands` 0xC0..0xDF, `agrees mame 2`: `agrees-no`. Line 576 only sets `m_flags = I8251_NEXT_MODE`. The sentence says an internal Reset is initiated, but the comment at i8251.cpp 572-575 says the chip is "not completely reset", and there is no `differs` note.
- `6821pia-device` row 12: `over`. Lines 666-668 never name CA2 (true around: MC6821.raw.txt:662-668).
- `6821pia-device` row 101: `vs`. Official row 3 and line 489 speak of CA2 as an input after reset, so the note is not `extra`.
- `6850acia-device` row 101: `over`. "Divide value of master reset" is not in lines 89 and 151-153 (true around: 6850acia.cpp:32-38 and 202).
- `6850acia-device` `agrees mame 7`: `agrees-no`. Line 243 masks the interrupt on CTS, but the row also says CTS inhibits the TDRE bit, which happens at 6850acia.cpp:160-163.
- `acia6850` 0x00 read 102: `over`. "An overrun sets no interrupt" needs `update_irq` (251-254) to be the only source.
- `acia6850` 0x00 write 4: `over`. Lines 563-564 do not say CR0 and CR1 provide the master reset (true around: 561-564).
- `acia6850` 0x01 read 4 and 5: `over`. The subject of the cleared item is in the neighbouring line (436-437, 438-441).
- `acia6850` 0x01 read 101: `vs`. Official lines 438-440 speak of overrun and the data read, so the note should be `differs` or `absent`, not `extra`.
- `acia6850` 0x01 read `agrees mame 2`: `agrees-no`. Line 301 returns `m_rdr`, but the RS-high selection is at line 314 and is not cited.
- `acia6850` 0x01 write `agrees mame 3`: `agrees-no`. Lines 271-272 clear TDRE, but the interrupt is only recomputed inside `update_irq`, which is merely called at line 275. It should be `unfollowed` or cite the effect.
- `mc68681-device` row 104: `over`. "The flag that a vector has been read" is a gloss of the name (true around: mc68681.h:221).
- `mc68681` 0x00 write 101: `over`. "MR1 bits 4:3" needs line 1671.
- `mc68681` 0x00 write 103: `over`. "MR2 bits 1:0 are not used" needs every use of MR2 in the file.
- `mc68681` 0x00 write `unfollowed mame 9`: `unfollowed-no`. The cited line 1717 already shows `(MR1 & 3) + 5` passed as the data bits, which is what the row says.
- `mc68681` 0x01 read 101: `over`. "After the start bit" is the comment at line 1488, not in the cited lines.
- `mc68681` 0x01 write rows 101, 102, 103: `wrong`. The `ip3clk` and `ip5clk` selection for codes 1110 and 1111 sits inside `if (BIT(ACR, 7) == 0)` at 1135. With ACR[7]=1, line 1164 gives 0.
- `mc68681` 0x01 write `agrees mame 6`: `agrees-no`. Same ACR[7] condition, which the row does not have.
- `mc68681` 0x02 read 101: `over`. "Ends in the default branch" needs the case list; the switch at 684-766 has no case 0x02.
- The remaining `over` rows are the four patterns above. The row-level detail for each is in `reader.tsv`.