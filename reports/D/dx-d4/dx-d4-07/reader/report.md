SLICE dx-d4-07 (ports, entries 0x330..0x38F)

- Rows read: 280 (23 entries).
- Closures read: 0 (this slice carries none).
- Verdicts: ok 270, over 9, wrong 1, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0.

Lines that are not `ok`:

1. `ibm-pc:port:0x340..0x357` row 4 — **wrong**. PORTS.B 3257-3260: 034C reserved plus 034D/034E/034F not used are four bytes after 034A-034B, not three.
2. `ibm-pc:port:0x34C..0x34F` row 1 — **over**. PORTS.B 3624-3631 gives eight selectable settings, each a pair of 16-port blocks, not eight blocks.
3. `ibm-pc:port:0x330..0x333` row 21 — **over**. PORTS.B 2449 gives FFh 2.2 Mb/s only; "2.2 or 3.3" belongs to 2594 (true around: rbil61:PORTS.B:2594).
4. `ibm-pc:port:0x378..0x37A` row R — **over**. The quoted printer.cpp 2582-2583 have the 0df return but not the name; PRINTER_readstatus is at 2575 (true around: dosbox-x:src/hardware/parport/printer.cpp:2575-2583).
5. `ibm-pc:port:0x388..0x38B` row R — **over**. Quoted adlib.cpp 1358-1365 stops at the branch; chip[0].Read() and 0xff are at 1366 and 1368 (true around: dosbox-x:src/hardware/adlib.cpp:1366-1369).
6. `ibm-pc:port:0x388..0x38B` row S — **over**. The quoted 1320 stores reg.normal but nothing shows the even/odd-port split; port&1 is at 1255 and the else arm at 1297 (true around: dosbox-x:src/hardware/adlib.cpp:1255-1270,1297-1321).
7. `ibm-pc:port:0x388..0x38F` row R — **over**. Quoted 1358-1365 lacks the MODE_OPL3 returns at 1366/1368, and its own 1358-1359 shows 038Bh returning CtrlRead() in OPL3GOLD, so 0FFh is stated without its mode (true around: dosbox-x:src/hardware/adlib.cpp:1366-1369).
8. `ibm-pc:port:0x388..0x38F` row S — **over**. The quoted 1320 stores reg.normal but nothing shows the even/odd-port split; port&1 is at 1255 and the else arm at 1297 (true around: dosbox-x:src/hardware/adlib.cpp:1255-1270,1297-1321).
9. `ibm-pc:port:0x380..0x38C` row R — **over**. OPL_Read only calls module->PortRead (1447); the branch returns chip[0].Read()/0xff at 1366/1368 are not quoted (true around: dosbox-x:src/hardware/adlib.cpp:1366-1369).
10. `ibm-pc:port:0x380..0x38C` row T — **over**. The return 0xff for ports 038Ah/038Bh (port&3 != 0) is at 1368 and is not quoted (true around: dosbox-x:src/hardware/adlib.cpp:1368).

Written to `reader.tsv` (280 lines) and `times.tsv` in the slice's reader folder.