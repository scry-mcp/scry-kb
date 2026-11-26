SLICE mame-e2-sound-09 (dictionary es5505, entries 0x00..0x01, 0x02..0x03, 0x04..0x05, 0x06..0x07, 0x08..0x0C, 0x0D..0x0F)

Rows read: 98. Closures read: 24 (`agrees` closures, as printed).

Verdicts: ok 119, vs 2, agrees-no 1; over 0, wrong 0, party 0, unfollowed-no 0, unfollowed 0, unreadable 0.

Lines that are not `ok`:

- es5505:register:0x00..0x01:write, row 25, vs: `mame:src/devices/sound/es5506.cpp:1577,1884` show it, but `datasheet:ES5505.raw.txt:147-148` and `150-152` speak of these bits (every bit read and written; eight bit register): forcing bits 15-12 departs, so it is differs on row 2 or 4, not extra.
- es5505:register:0x00..0x01:write, agrees mame 2, agrees-no: `mame:src/devices/sound/es5506.cpp:1577-1588,1713-1718` write the control register only, bits 0-7 and 8-11, and 1577 forces bits 15-12; a row of every bit of every voice register is not done by them.
- es5505:register:0x0D..0x0F:write, row 104, vs: `mame:src/devices/sound/es5506.cpp:204,431,163` say it, but `datasheet:ES5505.raw.txt:133-135` speaks of bit 7 and bits 4-0 after the read, so the acknowledgement's 0x80 is documented behaviour and not extra.

Files written: `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-e2-sound/mame-e2-sound-09/reader/reader.tsv` and `times.tsv`. Nothing else edited, no commit, no test, no other model.