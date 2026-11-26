SLICE mame-snd3-04 (lane mame-snd3, dictionary ym2610, emulator mame)

- Rows read: 82 (doc rows plus MAME notes), across all 22 entries of the list.
- Closures read: 41 (all `agrees`; there are no `unfollowed`).
- Verdicts: ok 118, over 2, agrees-no 3, wrong 0, vs 0, party 0, unfollowed-no 0, unreadable 0. The 123 lines are the 82 rows plus the 41 closures.
- Files written: `reader/reader.tsv` and `reader/times.tsv`.

Lines that are not `ok`:

1. `ym2610:register:0x18`, row 101 → note 102: **over**. The sentence says "While START is set", but the cited lines (`ymfm_adpcm.cpp:627-636`) show `m_regs.execute()`. START is bit 7 of register 0x10 and `execute()` reads that bit, but no cited line shows it (true around: `ymfm_adpcm.h:272`).
2. `ym2610:register:0x1C`, `agrees mame 3`: **agrees-no**, only part. The lines show `m_flag_mask = ~data & 0xbf`, so D6 is excluded. They do not show that D7 is the ADPCM-B flag or that D5 to D0 are the ADPCM-A flags (true around: `ymfm_opn.cpp:2030-2031`, `2174`, `2182-2183`).
3. `ym2610:register:0x1C`, `agrees mame 4`: **agrees-no**, more than the row. Lines `2029` and `2031` also clear the latched `m_eos_status` and the ADPCM-B EOS when a bit is written 1. The row only says the flag reads 0, and no `extra` note covers the clearing.
4. `ym2610:register:0x14..0x15`, `agrees mame 4`: **agrees-no**, only part. The lines show `end()` as `regdata[4] | regdata[5]<<8` and a constant shift of 8. None uses `end()` as address bits 23 to 8 (true around: `ymfm_adpcm.cpp:691-692`, where `unitaddr = curaddress >> shift` is compared with `end()`).
5. `ym2610:register:0x14..0x15`, row 101: **over**. "8 here" rests on `ymfm_opn.cpp:1854` alone, which does not show that 8 is the address shift (true around: `ymfm_adpcm.cpp:390-391`, `843-847`, `658-659`). "It stops" is not shown either: the cited body only returns true (true around: `ymfm_adpcm.cpp:672-675`, the comment "returns true if the end is hit").

I checked the first three entries of the review file (0x00..0x0C) only to find where my list starts; I did not judge them.