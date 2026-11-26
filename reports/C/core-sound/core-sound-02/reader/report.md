SLICE core-sound-02 (ymf262 only; the three sn76496 entries could not be read)

- **Rows read:** 76 (doc rows plus emulator notes), in the 19 `ymf262` entries of my list.
- **Closures read:** 64 `agrees`. There were 0 `unfollowed`.
- **Not read:** the three sn76496 entries (`chip:device:sn76496`, `sn76496:register:0x00`, `0x01`). `sn76496-device.json` and `sn76496.json` are not in `pkg/knowledge_rows/chips`, and there is no review file for them.
- **Verdict counts (141 lines in `reader.tsv`):** ok 97, agrees-no 21, over 18, vs 4, wrong 1, party 0, unreadable 0, unfollowed-no 0. One row, `0x105` dosbox-x 102, carries two verdicts (over and vs), so the lines exceed the 140 rows and closures.
- **Not done:** `rows check` was not run (the mandate forbids running tests), and no source file was edited. I did open the writer's `counts.md` and its two check files while listing the folder; none of it entered a verdict.

Every line that is not `ok`:

- **wrong**
  - `0xE0..0xF5` dosbox-x 101. `dbopl.h:30` has `#define DBOPL_WAVE WAVE_TABLEMUL`, so the `WaveHandlerTable` arm at `dbopl.cpp` 519-520 is not compiled. The build takes the `waveBase`/`waveStart`/`waveMask` arm at 522-524. The "masked value" is line 517, which is not quoted.
- **agrees-no**
  - `0x20..0x35` dosbox-x 6 (EGT): lines 469-473 only set or clear the SUSTAIN `rateZero` flag. The release rate taking effect is at 416-426 (SUSTAIN falls through to RELEASE).
  - `0x105` mame 3: lines 1363-1368 only latch the address with bit 8 kept. The data write is `write_data`, which is not in the lines.
  - `0x105` dosbox-x 3: lines 1195-1196 only return `0x100|val`. The A1-high `case 2` (line 1192) and any data write are not cited.
  - `0x104` dosbox-x 2: line 1136 also forces bit 7 (`0x80 | ...`). The row does not say it and no `extra` note covers it.
  - `0xC0..0xC8` dosbox-x 5: lines 764-777 use bit 0 of two channels' `regC0`. Nothing shown says the pairs are C0/C3, C1/C4, C2/C5 (true around: `dbopl.cpp:1321-1333`).
  - **Bank 2** (`0x120`, `0x140`, `0x160`, `0x180`, `0x1A0`, `0x1B0`, `0x1C0`, `0x1E0`), mame row 2 and dosbox-x row 2 in each: 16 of the 21. The store plus the bank offset formula (mame) and the `REGOP`/`REGCHAN` macro (dosbox-x, function passed as a parameter) do not show the repeated fields. The missing code is the accessors in `ymfm_opl.h` and the dispatch lines `dbopl.cpp` 1152-1184 (the exact lines are in `reader.tsv`).
- **vs**
  - `0x105` mame 101 and dosbox-x 102 (both `extra`): row 3 (`YMF262.raw.txt:586`, NEW=1, data written when A1=H) speaks of A1-high writes under NEW. What the emulators do at NEW=0 is a `differs` against that row.
  - `0xC0..0xC8` mame 101 and dosbox-x 102 (both `extra`): rows 7 and 8 (CHA..CHD select output) speak of the subject. dosbox-x 102 repeats lines 788-789, which already close the `agrees` of row 7.
- **over**
  - `0x20..0x35` row 7: "of a slot" is not in `YMF262.raw.txt:522`.
  - `0x105` dosbox-x 102: lines 1195-1198 do not show the A1-high port (true around: `dbopl.cpp:1189-1198`).
  - `0x105` mame 101: lines 1367-1368 do not show the A1-high port (true around: `ymfm_opl.cpp:1356-1368`).
  - **Bank 2** (`0x120` row 2; `0x140`, `0x160`, `0x180`, `0x1A0`, `0x1B0`, `0x1C0`, `0x1E0` rows 1 and 2): "for $x to $y" is not in the cited map line. The address lines are the ones next to it, e.g. `YMF262.raw.txt:287-289` for `0x140` (all ranges are in `reader.tsv`).

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/core-sound/core-sound-02/reader`. `reader.tsv` and `times.tsv` are the two the mandate asks for. `w.sh`, `show.sh` and `ids.txt` are helper files I left there.