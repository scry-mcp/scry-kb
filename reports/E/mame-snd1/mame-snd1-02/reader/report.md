SLICE mame-snd1-02

Rows read: 101. Closures read: 9. The 5 ym3526 entries (`ym3526-device` and registers 0x01 to 0x04) were not read. Their review files and dictionary files are not in the slice folder or in `pkg/knowledge_rows`, so nothing was examined. They are recorded as `NOT-READ`, not as a verdict. Those 5 entries need a writer pass first, or the dictionaries are missing from the lane package.

Counts:
- Rows: ok 89, over 11, vs 1, wrong 0, party 0, unreadable 0.
- Closures: ok 8, agrees-no 1, unfollowed-no 0.

`reader.tsv` and `times.tsv` are written in the reader folder.

Every line that is not `ok`:

- msm5205 `register:0x04` row 101, **over**: says `m_data` is "latched for the next capture". The quoted `.h:37` says only "latched after vclk callback". (true around: msm5205.cpp:175-193; `update_adpcm` reads `m_data` at 193)
- msm5205 `register:0x04` closure `agrees mame 2`, **agrees-no**: the row says the D0 input is unused in 3-bit mode. Line 255, `(data & 0x07) << 1`, keeps argument bit 0 (moved to bit 1) and drops bit 3. Only the stored nibble's bit 0 is forced to 0.
- msm5205 `register:0x05` row 102, **over**: "In that mode" needs the `else` at line 227, which is not quoted. (true around: msm5205.cpp:225-232)
- msm5205 `register:0x05` row 104, **over**: "only logs an error" relies on the `else` branch, 227-232, which is not quoted. (true around: msm5205.cpp:225-232)
- upd7759-device row 102, **over**: "header sample address shift" is a purpose. Line 269 only shows `m_sample_offset_shift = 1`. (true around: upd7759.h:86, upd7759.cpp:442-453)
- upd7759-device row 103, **over**: "paces the slave mode DRQ line" is not in line 271, which only allocates the timer. (true around: upd7759.cpp:565-583)
- upd7759-device row 105, **over**: "each nibble" at 4 clocks times the rate. Quoted 537 is the MSN state only. (true around: upd7759.cpp:537 and 548, the LSN state)
- upd7759 `register:0x01` row 5 (doc), **over**: "setting ST low releases standby". The quoted 21123-21125 do not mention ST. (true around: NEC-DSP-Speech-1992.raw.txt:21121-21125)
- upd7759 `register:0x02` row 101, **over**: "which busy_r then reports". Lines 388-389 do not show `busy_r`. (true around: upd7759.cpp:675-680)
- upd7759 `register:0x02` row 102, **vs**: tagged `absent` on the standby row. `busy_r` returns a definite 0 or 1 where the document says high impedance, so something observable happens in its place. It should be `differs`.
- upd7759 `register:0x04` row 102, **over**: "On a fall of MD" and the idle/RESET conditions are not in the quoted 663-664, which only show the stores. (true around: upd7759.cpp:658-664)
- upd7759-commands `0x00` row 102, **over**: "since the address bytes". Line 465 is not shown to sit in the state after the address bytes. (true around: upd7759.cpp:462-466)
- upd7759-commands `0x80..0xBF` row 101, **over**: "and reads the count". Quoted 502-504 only set the state to `STATE_NIBBLE_COUNT`. The read is at 522. (true around: upd7759.cpp:521-522)

One observation, not a verdict: for upd7759 `register:0x00`, the review's callee table names `shared:ay8910:device:ay8910` as the owner of `device_reset`. The real owner is `upd7759:device:upd7759`, at upd7759.cpp 279-311. The `unfollowed` closure itself is sound and is recorded as `ok`.