SLICE mame-e2-sound-04

- Rows read: 34 (10 entries of the `c6280` dictionary, all emulator notes)
- Closures read: 10 (`closed key 229` per entry; no `agrees`/`unfollowed`, as the dictionary has no official rows)
- Verdicts: ok 31, over 13, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0
- Files written: `reader/reader.tsv`, `reader/times.tsv`

Every line that is not `ok` (dictionary, entry, row, verdict, evidence):

```
c6280	c6280:register:0x01:write	2	over	57-58 read the two nibbles but show neither that the reader is the stream nor that they are its outputs; those are 45 and 75-79,168-169 (true around: c6280.cpp:45,75-79)
c6280	c6280:register:0x02:write	1	over	192 and 240 give the low eight bits and the retained 0x0f00, but not whose channel; chan is the selected one only at 224 (true around: c6280.cpp:224)
c6280	c6280:register:0x04:write	3	over	252 zeroes chan.index, which is the waveform's index only at 155-160 (true around: c6280.cpp:155-160)
c6280	c6280:register:0x04:write	4	over	256 loads chan.tick with the frequency; that tick is a counter is only 156-160 (true around: c6280.cpp:156-160)
c6280	c6280:register:0x04:write	6	over	63 and 66 show the six-channel loop and the enable gate, not that a channel sounds nor that the routine is the renderer (true around: c6280.cpp:45,98-105)
c6280	c6280:register:0x05:write	2	over	266 stores in chan.balance; the binding to the selected channel is 224 (true around: c6280.cpp:224)
c6280	c6280:register:0x05:write	3	over	70-71 take the two nibbles, but high as left and low as right is 75-79 and 168-169, and the reader being the stream is 45 (true around: c6280.cpp:45,75-79)
c6280	c6280:register:0x06:write	4	over	279-281 show case 0x40 and chan.dda, not that the switch tests chan.control (true around: c6280.cpp:271)
c6280	c6280:register:0x07:write	2	over	88 and 93 invert and shift, but the routine that reads is sound_stream_update at 45 (true around: c6280.cpp:45)
c6280	c6280:register:0x07:write	3	over	287 stores in chan.noise_control; the binding to the selected channel is 224 (true around: c6280.cpp:224)
c6280	c6280:register:0x08:write	3	over	116,120,129 give lfo_step * m_lfo_frequency into tick; that lfo_srcchan is channel 1 and that the LFO slows is 114,126-131 (true around: c6280.cpp:114,126-131)
c6280	c6280:register:0x09:write	3	over	101 is the DDA else-if; the waveform branch starts at 107 and the bit-7 test is 118, neither quoted; 132 gives the 0,2,4 shift (true around: c6280.cpp:107-118)
c6280	c6280:register:0x09:write	4	over	109-122 reset and reload, but lfo_srcchan is channel 1 at 114, tick is a counter at 126-127 and the routine is 45 (true around: c6280.cpp:45,114,126-127)
```