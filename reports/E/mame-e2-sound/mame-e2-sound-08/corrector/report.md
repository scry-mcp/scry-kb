SLICE mame-e2-sound-08 (lane mame-e2-sound, dictionary `c352`, 10 entries)

FIXED 24

- 0x00 row 2, 0x01 row 2, 0x02 row 2, 0x03 row 13, 0x04 row 3, 0x05 row 3, 0x06 row 3, 0x07 row 3: the write sentence now rests on the signature at `c352.cpp:200` (data, mem_mask), the register's mapping line (206–213) and `COMBINE_DATA`'s body at `emumem.h:2754`, beside 216-221.
- 0x200 row 2: added the signature (200) and `emumem.h:2754`.
- 0x03 row 1: added `c352.cpp:209` (flags mapping) and 227 (the 0x202 branch).
- 0x03 row 2: replaced 93/98 with 90-99 (both loop branches and their LOOPHIST stores), added 121 (`sound_stream_update`) and 138 (the `fetch_sample` call in the stream loop).
- 0x03 row 7: added 149 (counter is the low 16 bits of the sum).
- 0x03 row 8: widened 90-94 to 88-94, added 211 and 213.
- 0x03 row 9: widened 95-99 to 88-99, added 236 and 213.
- 0x03 row 10: added 88 (the wave_end test).
- 0x04 row 1: added 234 and 211.
- 0x04 row 2: widened 90-98 to 88-98, added 236, 213, 211.
- 0x05 row 1: added 234 and 210.
- 0x05 row 2: added 236 (the key-on use "instead" contrasts).
- 0x06 row 1: added 212 (register 6 maps to wave_end).
- 0x07 row 1: added 88.
- 0x07 row 2: added 211.
- 0x202 row 3, 0x202 row 4: added 234 (the key-on test).

KEPT 0 (no line to show the reader wrong; every `over` stood).

CHECK
- c352: `rows check --partial` exit 0 (TOTAL entries 10, items 79, open 0, faults 0).

ALSO CHANGED
- None. The second pass over the 26 rows the reader marked `ok` found no repeated slip: every one already quotes the line its sentence depends on, including the three negations (`every`/`only`), which cite their whole body (0x202 rows 1, 2 and 6).

QUESTIONS
- None.

Files left: `corrector/corrections.tsv`, `review-c352.txt` regenerated in the slice folder. No commit, no test, no other model.