SLICE: dx-d2-02 (dictionary `vectors`, DOSBox-X), entries `ibm-pc:vector:0x16` through `0x2B`.

Rows read: 73 (48 doc, 25 dosbox-x).
Closures read: 19.

Verdict counts: 86 ok, 2 over, 4 agrees-no.

Lines that are not `ok`:

```
vectors	ibm-pc:vector:0x16	agrees dosbox-x 2	agrees-no	1334-1336 return the buffered key word in reg_ax; that AH is the scan code and AL the character is where the word is built (scan<<8 | char), src/dos/dos_keyboard_layout.cpp:675, not cited
vectors	ibm-pc:vector:0x24	4	over	421-432 show only the PSP SaveVectors/RestoreVectors bodies; "when the program ends" is the call at src/dos/dos_execute.cpp:131 (true around: src/dos/dos_execute.cpp:131)
vectors	ibm-pc:vector:0x24	agrees dosbox-x 3	agrees-no	428-432 show RestoreVectors copying int_24 from the PSP into the vector table; that it runs at termination, curpsp.RestoreVectors() at src/dos/dos_execute.cpp:131, is not cited
vectors	ibm-pc:vector:0x27	agrees dosbox-x 2	agrees-no	3477-3486 resize memory to para from reg_dx and call DOS_Terminate; "never returns" is the stack rewritten to the INT 22 address (src/dos/dos_execute.cpp:146-155), not cited, and 3485 returns CBRET_NONE
vectors	ibm-pc:vector:0x2B	3	over	10148-10154 give the call_default loop for vectors below 60h but not that the handler returns; CB_IRET is at src/cpu/callback.cpp:878-879 (true around: src/cpu/callback.cpp:878-879)
vectors	ibm-pc:vector:0x2B	agrees dosbox-x 2	agrees-no	10151-10154 and 878-879 show every vector below 60h taken by an IRET default; "not used" needs the DOS install list, which has no 0x2B entry (src/dos/dos.cpp:4781-4841)
```

Written: `reader/reader.tsv` and `reader/times.tsv`. Nothing else touched.