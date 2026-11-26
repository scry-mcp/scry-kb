SLICE mame-e2-video-02 (dictionary ppu2c0x)

Rows read: 53. Closures read: 11.

Verdicts: ok 60 (49 rows, 11 closures); over 4; wrong 0; vs 0; party 0; agrees-no 0; unfollowed-no 0; unreadable 0.

Not ok:

- ppu2c0x:register:0x2002 row 4 over: cites only 1155; "the next scroll or address write is a first write" needs 1277 and 1309 (true around: mame:src/devices/video/ppu2c0x.cpp:1276-1318)
- ppu2c0x:register:0x2005 row 1 over: quotes show the first/second write toggle; no cited line shows the other handler is 0x2006's address register (true around: mame:src/devices/video/ppu2c0x.cpp:1298-1299)
- ppu2c0x:register:0x2006 row 1 over: quotes show the two writes and the flip; no cited line shows the other handler is 0x2005's scroll register (true around: mame:src/devices/video/ppu2c0x.cpp:1276-1277)
- ppu2c0x:register:0x2007 row 1 over: 1322 computes the write address and 1331/1182 add the increment; no cited line reads or writes the video memory (true around: mame:src/devices/video/ppu2c0x.cpp:1166-1183, 1320-1333)