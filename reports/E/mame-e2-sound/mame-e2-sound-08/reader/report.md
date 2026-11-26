SLICE mame-e2-sound-08
Rows read: 44
Closures read: 6
Verdicts: ok 26, over 24

Non-ok lines:

c352	c352:register:0x00:write	2	over	216-221 show read, COMBINE_DATA and store only; "the data" and the memory mask are the parameters at 200, register 0's mapping is 206 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x01:write	2	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 1's mapping is 207 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x02:write	2	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 2's mapping is 208 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x03:write	1	over	52-54 give the three bits and 132/234/251 use them; register 3's mapping is 209 and the 0x202 handler the two flags act in is 227, neither quoted (true around: c352.cpp:209,227)
c352	c352:register:0x03:write	2	over	55-57 give the three names and 93/98 set LOOPHIST; that 93/98 sit in the loop branches is 90 and 95, and that the routine is the stream is 138, none quoted (true around: c352.cpp:90-99,138)
c352	c352:register:0x03:write	7	over	154-155 interpolate with v.counter; that v.counter is the low 16 bits of the sum is 149, not quoted (true around: c352.cpp:149)
c352	c352:register:0x03:write	8	over	77 (reverse clear) and 90-94 (link and loop) show the jump; "at wave_end" is 88 and registers 5 and 7 are 211/213, none quoted (true around: c352.cpp:88,211,213)
c352	c352:register:0x03:write	9	over	77 and 95-99 show the loop; "at wave_end" is 88, "link clear" is the else of 90, the kept bank mask is 236 and register 7 is 213, none quoted (true around: c352.cpp:88,90,213,236)
c352	c352:register:0x03:write	10	over	95-105 show loop clear and its three effects; "at wave_end" is the enclosing test at 88, not quoted (true around: c352.cpp:88)
c352	c352:register:0x03:write	13	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 3's mapping is 209 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x04:write	1	over	210 indexes register 4 to wave_bank and 236 shifts it above wave_start; "key on" is the test at 234 and register 5 is 211, neither quoted (true around: c352.cpp:234,211)
c352	c352:register:0x04:write	2	over	77 and 90-98 show the two loop branches; "at wave_end" is 88, the bank kept is 236 and registers 7 and 5 are 213/211, none quoted (true around: c352.cpp:88,211,213,236)
c352	c352:register:0x04:write	3	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 4's mapping is 210 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x05:write	1	over	211 indexes register 5 to wave_start and 236 ORs it under wave_bank << 16; "key on" is the test at 234 and register 4 is 210, neither quoted (true around: c352.cpp:234,210)
c352	c352:register:0x05:write	2	over	77 and 90-93 show wave_start << 16 in the link-and-loop branch; "instead" contrasts its key-on use at 236, not quoted (true around: c352.cpp:236)
c352	c352:register:0x05:write	3	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 5's mapping is 211 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x06:write	1	over	75-88 compare the low 16 bits of pos with wave_end; that wave_end is register 6 is 212, not quoted (true around: c352.cpp:212)
c352	c352:register:0x06:write	3	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 6's mapping is 212 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x07:write	1	over	213 indexes register 7 to wave_loop and 95-99 put it in the low bits; "when the sample reaches wave_end" is 88, not quoted (true around: c352.cpp:88)
c352	c352:register:0x07:write	2	over	77 and 90-93 show wave_loop under wave_start << 16; "register 5" rests on 211, not quoted (true around: c352.cpp:211)
c352	c352:register:0x07:write	3	over	216-221 show read, COMBINE_DATA and store only; data and mem_mask are the parameters at 200, register 7's mapping is 213 and COMBINE_DATA's body is emumem.h:2754, none quoted (true around: c352.cpp:200-214; emumem.h:2754)
c352	c352:register:0x200:write	2	over	222-226 show the branch, COMBINE_DATA(&m_control) and a logerror naming data and mem_mask; the merge under the mask is the macro body at emumem.h:2754, not quoted (true around: emumem.h:2754)
c352	c352:register:0x202:write	3	over	236-243 do the six stores; "key on" is the test at 234, not quoted (true around: c352.cpp:234)
c352	c352:register:0x202:write	4	over	245-246 zero the four curr_vol entries; "key on" is the test at 234, not quoted (true around: c352.cpp:234)