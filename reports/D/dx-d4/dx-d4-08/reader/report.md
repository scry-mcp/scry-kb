SLICE dx-d4-08: 25 entries of the `ports` dictionary, 291 rows read, 0 closures read.

Verdicts: ok 275, over 15, wrong 1 (vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0).

Every line that is not `ok`:

- `ibm-pc:port:0x3BC..0x3BF` N over: the quoted array line 45 gives 0378 first but not that parallel1 is enabled by default or that 03BC-03BF have no handler (true around: dosbox-x:src/dosbox.cpp 4651,4709)
- `ibm-pc:port:0x3C6..0x3C9` 1 over: "PEL mask and address, and PEL data" are not in the quoted header 5286-5288 (true around: rbil61:PORTS.B 5291,5297,5346,5356)
- `ibm-pc:port:0x3CA..0x3CD` M over: the quote 163-167 is read_p3cc's tail; read_p3ca's body (`return 0`) is 168-173 (true around: dosbox-x:src/hardware/vga_misc.cpp 168-173)
- `ibm-pc:port:0x3CE..0x3CF` 5 over: "in read mode 1" is not in 5496-5504 nor elsewhere in PORTS.B; only the read-mode bit is 5524, and the compare-in-mode-1 statement is the emulator's comment (true around: dosbox-x:src/hardware/vga_gfx.cpp 73-75)
- `ibm-pc:port:0x3D0..0x3D3` 1 over: "CRT index and data" roles are not in 5613-5615; they are 5620-5629 (true around: rbil61:PORTS.B 5620-5629)
- `ibm-pc:port:0x3D0..0x3D3` 2 over: "CRT index" is not in 5615/5617; 03D4 is the index at 5622 (true around: rbil61:PORTS.B 5622)
- `ibm-pc:port:0x3D0..0x3D3` 3 over: "CRT data" is not in 5616/5618; 03D5 is the data register at 5628 (true around: rbil61:PORTS.B 5628)
- `ibm-pc:port:0x3D0..0x3D3` 4 over: "CRT data" is not in 5616/5618; 03D5 is the data register at 5628 (true around: rbil61:PORTS.B 5628)
- `ibm-pc:port:0x3D6..0x3D7` 1 over: "CRT index and data" roles are not in 6520-6522; they are 5620-5629 (true around: rbil61:PORTS.B 5620-5629)
- `ibm-pc:port:0x3D6..0x3D7` 3 over: "CRT index" and "data" are not in 6522/6525; the 03D4/03D5 roles are at 5622,5628 (true around: rbil61:PORTS.B 5622,5628)
- `ibm-pc:port:0x3D6..0x3D7` 4 over: "CRT data" is not in 6525; 03D5 is the data register at 5628 (true around: rbil61:PORTS.B 5628)
- `ibm-pc:port:0x3F0..0x3F7` 4 over: the DOR field list is not in the quoted 8117 (true around: rbil61:PORTS.B 8223-8233)
- `ibm-pc:port:0x3F0..0x3F7` 6 over: RQM, busy and drive busy are not in the quoted 8125-8129; only non-DMA mode and bit 5 direction are (true around: rbil61:PORTS.B 8257-8268)
- `ibm-pc:port:0x3F0..0x3F7` 7 over: "sets the rate and can reset the controller" is not in the quoted 8130 (true around: rbil61:PORTS.B 8271-8283)
- `ibm-pc:port:0x3F0..0x3F7` Q wrong: the sentence names fdc_baseio_w (floppy.cpp 2581, the write handler); case 4 at 2653 is in fdc_baseio_r (2628)
- `ibm-pc:port:0x3F8..0x3FF` O over: the quoted array line 441 gives the base only; "serial1 defaults to dummy" and the install are dosbox.cpp 4528 and serialport.cpp 1130,1188-1190 (true around: dosbox-x:src/dosbox.cpp 4527-4530)