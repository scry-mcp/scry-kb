SLICE dx-svc1-03 (lane dx-svc1): rows 328, closures 21 (all `agrees dosbox-x`, in int2f).
Verdicts: ok 344, over 4, agrees-no 1. Written to `reader/reader.tsv`; times in `reader/times.tsv`.

Not ok:

```
int2f	ibm-pc:call:0x2F/0x15/0x0F	25	over	line 915 stores 00 08 at 05h; that 0x0800 is the block size and not a block count is not in the quote (true around: src/dos/dos_mscdex.cpp:939 'dirSize -= 2048;')
int2f	ibm-pc:call:0x2F/0x15/0x0F	agrees dosbox-x 22	agrees-no	924 copies only min(readBuf[0x20],38) name bytes into writeBuf[0x18] (911 leaves writeBuf unset), so no NUL and no zero-fill: the 38-byte field is not the ASCIZ name row 22 promises; the missing fill would sit beside 924
int2f	ibm-pc:call:0x2F/0x15/0x10	9	over	1035-1036 make the status DONE only when dinfo.lastResult was true (zeroed at src/dos/dos_mscdex.cpp:359, set true at 1050), so 'still reported done' holds from the second request on, not for the first
int2f	ibm-pc:call:0x2F/0x15/0x10	10	over	1020-1021 show only the guard; that every valid request is sent and no nesting is counted is the body at src/dos/dos_mscdex.cpp:1023-1027, not in the quote (true around: src/dos/dos_mscdex.cpp:1023-1027)
int2f	ibm-pc:call:0x2F/0x15/0x10	11	over	0x0F is not in the quote: 1572 stores DOSERR_INVALID_DRIVE (true around: include/dos_inc.h:461 '#define DOSERR_INVALID_DRIVE 15')
```