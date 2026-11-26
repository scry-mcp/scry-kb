SLICE: mame-e2-sound-15

Rows read: 80
Closures read: 0
Verdicts: ok 73, over 7, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

```
ymf278b  ymf278b:register:0x03:write  1  over  180 names memory_address() and its 0x03/0x04/0x05 assembly; nothing in it says the memory is external (true around: mame:3rdparty/ymfm/src/ymfm_pcm.cpp:679-680)
ymf278b  ymf278b:register:0x04:write  1  over  180 names memory_address() and its 0x03/0x04/0x05 assembly; nothing in it says the memory is external (true around: mame:3rdparty/ymfm/src/ymfm_pcm.cpp:679-680)
ymf278b  ymf278b:register:0x05:write  1  over  180 names memory_address() and its 0x03/0x04/0x05 assembly; nothing in it says the memory is external (true around: mame:3rdparty/ymfm/src/ymfm_pcm.cpp:679-680)
ymf278b  ymf278b:register:0x06:write  1  over  181 memory_data() returns m_regdata[0x06]; the line does not say the register is external memory (true around: mame:3rdparty/ymfm/src/ymfm_pcm.cpp:679-680)
ymf278b  ymf278b:register:0x68..0x7F:write  7  over  340-342 take the pair at ch_output_channel*2 but the number of pairs is OUTPUTS = 4, not quoted (true around: mame:3rdparty/ymfm/src/ymfm_pcm.h:154)
ymf278b  ymf278b:register:0x80..0x97:write  2  over  94-98 index s_lfo_steps into cache.lfo_step only; adding it to the LFO counter is 268, not quoted (true around: mame:3rdparty/ymfm/src/ymfm_pcm.cpp:268)
ymf278b  ymf278b:register:0xC8..0xDF:write  3  over  149-156 give effective_rate alone; the release rate goes through it at 127, not quoted (true around: mame:3rdparty/ymfm/src/ymfm_pcm.cpp:127)
```

Files written: `reader/reader.tsv` (80 rows, written as read) and `reader/times.tsv` (start 1795552920, end 1795553033).