SLICE mame-e2-sound-06 (rf5c68)

Rows read: 42
Closures read: 32 (14 `agrees`, 18 reason closures over code and official lines)
Verdicts: ok 71, over 1, wrong 0, vs 0, party 0, agrees-no 2, unfollowed-no 0, unreadable 0
Files: `reader/reader.tsv`, `reader/times.tsv` (nothing else written)

Not ok:

- rf5c68:register:0x07:write | row 8 | over | "the bank value from bits 3 to 0" stated unconditionally contradicts its own quote 544-545: when MOD is H, bits 2-0 fill the CBs (true around: datasheet:RF5C68A.raw.txt:544)
- rf5c68:register:0x07:write | agrees mame 3 | agrees-no | 256 stores bit 7 in m_enable only; the start/stop the row names is rf5c68.cpp:122-126 (sound_stream_update returns when !m_enable), not cited
- rf5c68:register:0x07:write | agrees mame 6 | agrees-no | 257-258 store m_cbank only; that the bank selects the internal memory accessed is rf5c68.cpp:217 (`pcm_channel &chan = m_chan[m_cbank]`), not cited

All 417 quoted lines in `review-rf5c68.txt` were compared against MAME at mame0289 and the RF5C68A capture; every quote matches its source line.