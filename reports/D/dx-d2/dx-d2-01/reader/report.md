SLICE dx-d2-01

Rows read: 67 (vectors `ibm-pc:vector:0x00`–`0x15`, all 22 entries of reader-entries.tsv).
Closures read: 19 (`agrees dosbox-x`, all of them).
Verdicts: 81 `ok`, 5 `over`.

Every line that is not `ok`:

```
vectors	ibm-pc:vector:0x05	5	over	quoted 10483-10485 write byte 0xcf with no gloss; IRET is named only in the same file at 10490 (true around: src/ints/bios.cpp:10490)
vectors	ibm-pc:vector:0x05	6	over	quoted 10483-10485 write byte 0xcf with no gloss; single IRET rests on that byte's meaning, named at 10490 (true around: src/ints/bios.cpp:10490)
vectors	ibm-pc:vector:0x0D	3	over	quoted 7698-7709 are bare port writes; masking and the PIC acknowledge are 8259 semantics not named there (true around: src/hardware/pic.cpp:257-283)
vectors	ibm-pc:vector:0x0E	3	over	quoted 10455 only sets callback[13] at 0x0E; floppy and IRQ6 are named where it is installed (true around: src/ints/bios.cpp:12412-12413)
vectors	ibm-pc:vector:0x0F	3	over	same 7698-7709 quote; masking and the PIC acknowledge are 8259 semantics not named in the lines (true around: src/hardware/pic.cpp:257-283)
```

`reader.tsv` and `times.tsv` are written in the reader folder; nothing else was touched.