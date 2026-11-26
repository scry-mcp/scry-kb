SLICE dx-g7-sbdsp-cmd-01
rows read: 118
closures read: 42

ok: 144
over: 6
wrong: 1
agrees-no: 5
unfollowed-no: 4

Not ok:

- sblaster-commands sblaster:command:0x10 row 7 over — (true around: src/hardware/sblaster.cpp 2129) the cited 2106-2117 stop at the 1 kHz cap; the mixer is set by chan->SetFreq at 2129
- sblaster-commands sblaster:command:0x14 agrees dosbox-x 3 agrees-no — "unsigned" is not in 2167-2168; sign=false and the m8 playback path are at 1362-1371 and 968-977
- sblaster-commands sblaster:command:0x24 agrees dosbox-x 3 agrees-no — "unsigned" is not in 2150-2151; recording=true only, the sign argument is at 1362-1371
- sblaster-commands sblaster:command:0x2C agrees dosbox-x 3 agrees-no — "unsigned" is not in 2158-2159; recording=true only, the sign argument is at 1362-1371
- sblaster-commands sblaster:command:0x1C agrees dosbox-x 3 agrees-no — "unsigned" is not in 2174-2175; dma.recording=false only, the sign argument is at 1362-1371
- sblaster-commands sblaster:command:0x38 unfollowed dosbox-x 2 unfollowed-no — 2178 itself takes dsp.in.data[0] as the byte passed to MIDI_RawOutByte, which is the row
- sblaster-commands sblaster:command:0x40 unfollowed dosbox-x 3 unfollowed-no — 2181 shows the row's relation inverted, rate = 256000000/(65536-(data[0]<<8)), so it is established by the cited line
- sblaster-commands sblaster:command:0x41 row 5 over — (true around: src/hardware/sblaster.cpp 1329 and 1394-1397) the cited 1330-1334 show the limit function only; that playback applies it is in DSP_PrepareDMA_Old at 1396
- sblaster-commands sblaster:command:0x41 unfollowed dosbox-x 2 unfollowed-no — 2196 itself splits data[0] as high byte and data[1] as low byte, which is the row
- sblaster-commands sblaster:command:0x42 unfollowed dosbox-x 2 unfollowed-no — 2196 itself splits data[0] as high byte and data[1] as low byte, which is the row
- sblaster-commands sblaster:command:0x48 agrees dosbox-x 2 agrees-no — 2204 shows only the size half; nothing cited shows the interrupt, which is raised in SB_OnEndOfDMA at 882-896
- sblaster-commands sblaster:command:0x91 row 5 over — (true around: src/hardware/sblaster.cpp 194) 1364 shows data[0..1] used, not that 91h reads no byte and the buffer is stale; the 0x90 row of DSP_cmd_len_sb at 194 shows the zero length
- sblaster-commands sblaster:command:0x04 row 2 wrong — 1995 and 1996 say bits 1 and 0 increment the memory index on write and read, so they do not only gate memory access
- sblaster-commands sblaster:command:0x04 row 4 over — (true around: src/hardware/sblaster.cpp 1988-1990) the SB16 guard is at 1988, outside the cited 1990
- sblaster-commands sblaster:command:0x08 row 4 over — (true around: src/hardware/sblaster.cpp 2016-2020) the cited 2015-2016 show only that data[0] is a subcommand and case 0x03; the chip version is the log at 2017 and the return at 2020
- sblaster-commands sblaster:command:0x15 row 2 over — (true around: src/hardware/sblaster.cpp 184 and 1364) the block size is taken from data[0..1] inside DSP_PrepareDMA_Old at 1364; the cited 2165-2168 only call it