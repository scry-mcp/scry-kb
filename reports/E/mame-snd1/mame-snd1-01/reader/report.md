SLICE mame-snd1-01

Rows read: 186. Closures read: 35 (31 `agrees`, 4 `unfollowed` that I judged `unfollowed-no`, plus the `unfollowed` closures I judged correct and counted as `ok`).

Verdicts: ok 199, over 14, vs 2, agrees-no 2, unfollowed-no 4, wrong 0, party 0, unreadable 0. The 199 `ok` count both rows and closures.

The review files hold 7 `ay8910` entries (`0x00..0x05`, `0x06`, `0x07`, `0x08..0x0A`, `0x0B..0x0C`, `0x0D`, `0x0E..0x0F`). `entries.tsv` lists 12 ids for that dictionary, with `0x07`, `0x0D`, `0x0E` and `0x0F` split by read and write and different names. I judged everything the review files print.

Lines that are not `ok` (the full evidence is in `reader.tsv`):

- ay8910-device, `chip:device:ay8910`, row 32: `over`. The cited lines are only `m_active = false; m_register_latch = 0;`. "The flag that says a valid address was latched" is not in them (true around: ay8910.cpp:1375-1379).
- ay8910-device, row 34: `over`. 0x0D is the value of `AY_EASHAPE`, which is not in the cited lines (true around: ay8910.h:165).
- ay8910-device, row 35: `over`. The cited lines define the AY8910 mask but do not apply it (true around: ay8910.cpp:1443).
- ay8910, `ay8910:register:0x0E..0x0F`, row 2: `over`. Lines 939-944 give only the Port A / R16 example. Nothing in the datasheet pairs R17 with port B.
- ay8910, `ay8910:register:0x07`, `unfollowed` row 3: `unfollowed-no`. cpp 959-971 show bits 0x40 and 0x80 choosing the port write callback arguments, which is what the row says.
- ay8910, `ay8910:register:0x0E..0x0F`, `unfollowed` row 2: `unfollowed-no`. cpp 996-1018 show the output bit gating the callback with `m_regs[AY_PORTA/B]`.
- ay8910-device, `unfollowed` rows 26 and 27: both `unfollowed-no`. `ay_set_clock` (cpp 1342-1349) shows the clock/16 against clock/8 choice that the rows describe.
- okim6295-device, `chip:device:okim6295`, row 101: `over`. "Pin 7 low" meaning state 0 is not in the lines (true around: okim6295.h:26-30).
- okim6295-device, row 102: `over`. "Four voices" and "a pending command byte" are not in the lines (true around: okim6295.h:87, okim6295.cpp:123).
- okim6295-device, row 103: `over`. "Set to low" needs `PIN7_LOW=0` (true around: okim6295.h:26-30).
- okim6295-device, `agrees` row 9: `agrees-no`. The lines pick divisor 132 when the state is truthy. No cited line says SS high is the truthy state (okim6295.h:26-30).
- okim6295, `okim6295:register:0x00:write`, row 105: `over`. Lines 235 and 292 do not show that the next byte is taken as the second byte (true around: okim6295.cpp:234-293).
- okim6295, `okim6295:register:0x00:write`, row 107: `over`. Nothing cited shows that the seven zero entries are indices 0x09 to 0x0F (true around: okim6295.cpp:59-77).
- okim6295-commands, `okim6295:command:0x00..0x7F`, `agrees` row 2: `agrees-no`. The lines start at a bare `else`. That bit I7 is 0 comes from line 296 and the no-pending-phrase condition from line 235, neither cited. With a phrase pending, MAME treats the byte as a second byte, not a stop, and no note says so.
- msm5205-device, `msm5205:device:msm5205`, row 102: `over`. That the five assignments are MAME's device reset, as against the RESET input, is not in them (true around: msm5205.cpp:105-116).
- msm5205-device, row 104: `vs`. Official rows 2 and 4 and the diagram text at 1134-1135 speak of 12-bit PCM into a 10-bit converter, so this is not a plain `extra`.
- msm5205, `msm5205:register:0x00`, row 101: `over`. "Of one constant" is not in h25-30 (true around: msm5205.h:14-21).
- msm5205, `msm5205:register:0x01`, row 101: `over`. "A write-line callback" is not in the cited lines (true around: msm5205.h:83).
- msm5205, `msm5205:register:0x01`, row 103: `vs`. Toggling VCK and calling its callback is the VCK output that official row 2 (1229-1230) speaks of. Only the capture scheduling is beyond it.
- msm5205, `msm5205:register:0x02`, row 102: `over`. "Output callback" and "bound by the driver" are not in h32 (true around: msm5205.h:84).
- msm5205, `msm5205:register:0x02`, row 104: `over`. Line 180 shows only the guard, not that the call sits inside it and nowhere else (true around: msm5205.cpp:180-181).

Files are in the slice's `reader` folder: `reader.tsv` and `times.tsv` (start and end epoch).