SLICE dx-g7-gameblaster-01 — cms

Rows read: 23
Closures read: 5 (17 cited places)
Verdicts: ok 15, over 10, agrees-no 3, wrong 0, vs 0, party 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

- `gameblaster:register:0x00  agrees dosbox-x 3  agrees-no` — 390/399-403 show data stored to the selected register, but "multiple data loads may follow" is not in the quote; it needs data_w whole (386-470, which never stores m_selected_reg; 374 is its only writer).
- `gameblaster:register:0x02  agrees dosbox-x 2  agrees-no` — 55-57/390/399-403 show the data write reaching the selected register, but "only the control-information is written" (command unchanged) needs data_w whole (386-470) and no cited line spans it.
- `gameblaster:register:0x03  agrees dosbox-x 2  agrees-no` — 52-54/374/390 show the command byte stored in m_selected_reg and data_w copying it into reg, but no cited line shows the data then written to that register (switch/store at 396-403 not cited).
- `gameblaster:register:0x04  1  over` — 137-141 show the gb guard and Install(cmsBase,read_cms_detect,IO_MB,16), but "sixteen ports" rests on Install's 4th argument being a port count, which the quoted line does not show (true around: src/hardware/iohandler.cpp:306-313, include/inout.h:148).
- `gameblaster:register:0x04  2  over` — 109-111 show only "case 0x4: retval = 0x7f; break;": neither the read handler (106) nor "switch (port - cmsBase)" (108) is quoted, so "a read of offset 4" is not shown (true around: src/hardware/gameblaster.cpp:106-108).
- `gameblaster:register:0x06  1  over` — 137-141 show the gb guard and Install(cmsBase + 4,write_cms_detect,IO_MB,12), but "twelve ports" rests on Install's 4th argument being a port count, absent from the quoted line (true around: src/hardware/iohandler.cpp:316-323, include/inout.h:155).
- `gameblaster:register:0x06  2  over` — 99-102 show only "case 0x6: case 0x7: cms_detect_register = (uint8_t)val; break;": neither the write handler (97) nor "switch (port - cmsBase)" (98) is quoted, so "a write to offset 6 or 7" is not shown (true around: src/hardware/gameblaster.cpp:97-98).
- `gameblaster:register:0x07  1  over` — 137-141 show the gb guard and Install(cmsBase + 4,write_cms_detect,IO_MB,12), but "twelve ports" rests on Install's 4th argument being a port count, absent from the quoted line (true around: src/hardware/iohandler.cpp:316-323, include/inout.h:155).
- `gameblaster:register:0x07  2  over` — 100-102 show only "case 0x7: cms_detect_register = (uint8_t)val; break;": neither the write handler (97) nor "switch (port - cmsBase)" (98) is quoted, so "a write to offset 7" is not shown (true around: src/hardware/gameblaster.cpp:97-98).
- `gameblaster:register:0x0A  1  over` — 137-141 show the gb guard and Install(cmsBase,read_cms_detect,IO_MB,16), but "sixteen ports" rests on Install's 4th argument being a port count, which the quoted line does not show (true around: src/hardware/iohandler.cpp:306-313, include/inout.h:148).
- `gameblaster:register:0x0A  2  over` — 112-115 show only "case 0xa: case 0xb: retval = cms_detect_register; break;": neither the read handler (106) nor "switch (port - cmsBase)" (108) is quoted, so "a read of offset 10 or 11" is not shown (true around: src/hardware/gameblaster.cpp:106-108).
- `gameblaster:register:0x0B  1  over` — 137-141 show the gb guard and Install(cmsBase,read_cms_detect,IO_MB,16), but "sixteen ports" rests on Install's 4th argument being a port count, which the quoted line does not show (true around: src/hardware/iohandler.cpp:306-313, include/inout.h:148).
- `gameblaster:register:0x0B  2  over` — 113-115 show only "case 0xb: retval = cms_detect_register; break;": neither the read handler (106) nor "switch (port - cmsBase)" (108) is quoted, so "a read of offset 11" is not shown (true around: src/hardware/gameblaster.cpp:106-108).