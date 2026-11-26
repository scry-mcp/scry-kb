SLICE mame-e2-sound-05 (nes_apu)

Rows read: 108
Closures read: 25
Verdicts: ok 117, over 16, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0
Files: `reader/reader.tsv`, `reader/times.tsv` (nothing else touched)

Not ok:

- nes_apu:register:0x4000:write | row 3 | over | 301-302 show only the set branch; the decayed level it replaces is 303-304, not quoted (true around: mame:src/devices/sound/nes_apu.cpp:303-304)
- nes_apu:register:0x4000:write | row 8 | over | rp2a03.cpp:22 maps the range to write; the offset-0 arrival is the handler's base subtraction at emumem_hedp.cpp:15 (true around: mame:src/emu/emumem_hedp.cpp:15)
- nes_apu:register:0x4001:write | row 4 | over | 279-282 show the add and the subtract on freq; that the value is a period, so larger is longer, is 295-299 and 531 (true around: mame:src/devices/sound/nes_apu.cpp:531)
- nes_apu:register:0x4004:write | row 3 | over | 301-302 show only the set branch; the decayed level it replaces is 303-304, not quoted (true around: mame:src/devices/sound/nes_apu.cpp:303-304)
- nes_apu:register:0x4005:write | row 4 | over | 279-282 show the add and the subtract on freq; that the value is a period, so larger is longer, is 295-299 and 531 (true around: mame:src/devices/sound/nes_apu.cpp:531)
- nes_apu:register:0x4008:write | row 3 | over | 330-338 keep the reload while bit 7 is set; the hold on the length counter is 340-341 and the renderer's call site is 770-780, neither quoted (true around: mame:src/devices/sound/nes_apu.cpp:340-341,770-780)
- nes_apu:register:0x4008:write | row 5 | over | 320-328 give the start gate and 587 the latency; the renderer's call site is 770-780 and that 587 sits in the WRC3 case of 0x400B is nes_defs.h:127, neither quoted (true around: mame:src/devices/sound/nes_apu.cpp:770-780, mame:src/devices/sound/nes_defs.h:127)
- nes_apu:register:0x4009:write | row 2 | over | 559-562 and 722-727 are quoted, but that offset 9 never equals 0x4009 needs the map and the base subtraction (true around: mame:src/devices/cpu/m6502/rp2a03.cpp:22, mame:src/emu/emumem_hedp.cpp:15)
- nes_apu:register:0x400A:write | row 2 | over | 564-566 store and break; 347 rebuilds from both bytes, but that this is the renderer and runs each sample is the call at 770-780 (true around: mame:src/devices/sound/nes_apu.cpp:770-780)
- nes_apu:register:0x400B:write | row 2 | over | 587 sets the latency and 322-328 gates the start, but a 240th of a frame is 87 and 114 and the renderer's calls are 770-780, neither quoted (true around: mame:src/devices/sound/nes_apu.cpp:87,114,770-780)
- nes_apu:register:0x400D:write | row 2 | over | 604-607 and 722-727 are quoted, but that offset 13 never equals 0x400D needs the map and the base subtraction (true around: mame:src/devices/cpu/m6502/rp2a03.cpp:22, mame:src/emu/emumem_hedp.cpp:15)
- nes_apu:register:0x400E:write | row 5 | over | 434-438 are the subclass's body; that this override is the one the device runs is 413 and nes_apu.h:63,104, not quoted (true around: mame:src/devices/sound/nes_apu.h:63,104, mame:src/devices/sound/nes_apu.cpp:413)
- nes_apu:register:0x4015:write | row 1 | over | 670-698 set the four tone channels; 705-706 show only bit 4's test, the DMC enable is 708-712 (true around: mame:src/devices/sound/nes_apu.cpp:705-713)
- nes_apu:register:0x4015:write | row 2 | over | 672-684 show two squares' clear branches; that the whole case stores no regs[] needs 669-721 (true around: mame:src/devices/sound/nes_apu.cpp:669-721)
- nes_apu:register:0x4015:read | row 1 | over | 731 names $4015 and 736-737, 749-756, 762 build and return the byte; the tests of bits 1-3 are 740-747, not quoted (true around: mame:src/devices/sound/nes_apu.cpp:740-747)
- nes_apu:register:0x4017:write | row 2 | over | 649-654 assign step_mode and frame_irq_enabled; that the whole case stores no regs[] needs 648-667 (true around: mame:src/devices/sound/nes_apu.cpp:648-667)