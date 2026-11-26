SLICE dx-d3-03

- Entries read: 30
- Rows read: 142
- Closures read: 97
- Verdicts: 235 ok, 4 over

Lines that are not `ok`:

```
bda	ibm-pc:memory:0040:0093	2	over	1050 says '(see #M0030)', not 'as at 0040h:0092h' (true around: rbil61:MEMORY.LST:1033 where 0092h's 7-3 also read #M0030)
bda	ibm-pc:memory:0040:0098	3	over	the quote is a bare 'case 0x86' with the comment 'BIOS - WAIT (AT,PS)'; INT 15/AH=86h is not in it (true around: dosbox-x:src/ints/bios.cpp:6652,6705 INT15_Handler and its switch(reg_ah))
bda	ibm-pc:memory:0040:00A8	20	over	1235 gives 'Mode 11h' with no line count and no display type, so the pairing the sentence gives it is not in the lines
bda	ibm-pc:memory:0040:00B5	1	over	1335-1336 give 'Dell 4xxDE' and Size BYTE but never the word flags; it is at 1338 'Bitfields for Dell 4xxDE flags' (true around: rbil61:MEMORY.LST:1338)
```