SLICE dx-d4-05

rows read: 140
closures read: 0
verdicts: ok 119, over 21, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

```
ports  ibm-pc:port:0x200..0x2FF  E  over  The addresses 0220h-0223h/0228h and 0224h-022Fh need base=sbbase=220, which no cited line shows (true around: src/hardware/adlib.cpp 1631; src/hardware/sblaster.cpp 4124,4155).
ports  ibm-pc:port:0x240..0x24F  P  over  Cites only 0x200+GUS_BASE/0x300+GUS_BASE and Range(16); "0240h by default" and "the configured base" are not in those lines (true around: src/dosbox.cpp 4280; src/hardware/gus.cpp 2477).
ports  ibm-pc:port:0x240..0x257  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x258..0x259  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x258..0x25F  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x260..0x268  P  over  Lines 382-383 parse base: into parallel_baseaddr and 244-245 install at base, but the link base=parallel_baseaddr[portnr] is not quoted (true around: src/hardware/parport/parport.cpp 204).
ports  ibm-pc:port:0x268..0x269  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x26E..0x26F  R  over  Says unconditionally that a read of 026Fh gives 0xFF; the cited lines give that only when nobody responded (239), and no hedge is in the sentence.
ports  ibm-pc:port:0x26E..0x26F  S  over  States the write reaches IO_WriteBlocked without the nobody-responded premise and without the dispatch lines; 62-66 show only the empty body (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x26E..0x26F  T  over  States the write reaches IO_WriteBlocked without the nobody-responded premise and without the dispatch lines; 62-66 show only the empty body (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x278..0x27A  P  over  Lines 382-383 parse base: into parallel_baseaddr and 244-245 install at base, but the link base=parallel_baseaddr[portnr] is not quoted (true around: src/hardware/parport/parport.cpp 204).
ports  ibm-pc:port:0x278..0x27F  P  over  Lines 382-383 parse base: into parallel_baseaddr and 244-245 install at base, but the link base=parallel_baseaddr[portnr] is not quoted (true around: src/hardware/parport/parport.cpp 204).
ports  ibm-pc:port:0x280..0x283  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x284..0x287  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x28C..0x28F  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x2A0..0x2A7  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x2A2..0x2A3  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x2A8..0x2A9  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x2B0..0x2BF  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x2B0..0x2DF  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
ports  ibm-pc:port:0x2B8..0x2B9  S  over  Cites only the empty body 62-66; "it reaches IO_WriteBlocked" is not in those lines (true around: src/hardware/iohandler.cpp 245-246,298).
```

The two `S` notes of `0x238..0x23B` and `0x23C..0x23F` were judged `ok`: their sentences state the "no device" premise and, as `absent`, cite the whole body where the store would be. The see-also closures printed in the review are not the emulator verdict closures the verdict set covers; no `agrees` or `unfollowed` closure appears in this slice.