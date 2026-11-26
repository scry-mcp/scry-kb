SLICE mame-e2-sound-11 (c140, c219)

Rows read: 102
Closures read: 1
Verdicts: ok 80 (79 rows + 1 closure), over 23

Not ok:

```
c140  c140:register:0x00:write  1  over  offset 0 -> volume_right only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x01:write  1  over  offset 1 -> volume_left only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x02:write  1  over  offsets 2/3 -> frequency_msb/lsb need c140.cpp:55-70; the per-sample loop at 271 is also uncited (true around c140.cpp:55-70,271)
c140  c140:register:0x03:write  1  over  offset 3 -> frequency_lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x04:write  1  over  offset 4 -> bank only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x06:write  1  over  offsets 6/7 -> start_msb/lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x07:write  1  over  offsets 7/6 -> start_lsb/msb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x08:write  1  over  offsets 8/9 -> end_msb/lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x09:write  1  over  offsets 9/8 -> end_lsb/msb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x0A:write  1  over  offsets 0xA/0xB -> loop_msb/lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x0B:write  1  over  offsets 0xB/0xA -> loop_lsb/msb only from the record layout c140.cpp:55-70, not quoted (true around)
c140  c140:register:0x1FA:write  3  over  635-638 assert the line, but the timer->int1_on binding is c140.cpp:121, uncited (true around c140.cpp:121)
c219  c219:register:0x00:write  1  over  offset 0 -> volume_right only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x01:write  1  over  offset 1 -> volume_left only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x02:write  1  over  offsets 2/3 -> frequency_msb/lsb need c140.cpp:55-70; the per-sample loop at 381 is also uncited (true around c140.cpp:55-70,381)
c219  c219:register:0x03:write  1  over  offset 3 -> frequency_lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x04:write  1  over  offset 4 -> bank only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x06:write  1  over  offsets 6/7 -> start_msb/lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x07:write  1  over  offsets 7/6 -> start_lsb/msb only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x08:write  1  over  offsets 8/9 -> end_msb/lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x09:write  1  over  offsets 9/8 -> end_lsb/msb only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x0A:write  1  over  offsets 0xA/0xB -> loop_msb/lsb only from the record layout c140.cpp:55-70, not quoted (true around)
c219  c219:register:0x0B:write  1  over  offsets 0xB/0xA -> loop_lsb/msb only from the record layout c140.cpp:55-70, not quoted (true around)
```

Written: `reader/reader.tsv` (103 lines, 5 fields each) and `reader/times.tsv` (start 1795545676, end 1795545888). Every quote line in both reviews was checked against `mame-mame0289/src/devices/sound/c140.cpp` and `c140.h`; no quote was missing or misnumbered.