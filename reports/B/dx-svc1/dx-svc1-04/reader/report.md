SLICE dx-svc1-04

Rows read: 355 (28 entries of int31: 0x31/0x02/0x11-0x13, 0x31/0x03/0x00-0x06, 0x31/0x04/0x00-0x01, 0x31/0x05/0x00-0x0B, 0x31/0x06/0x00-0x03)
Closures read: 0 (no `agrees`/`unfollowed` closures in this slice; every emulator half is an `absent` or `place` note)

Verdicts: ok 352, over 3, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Not ok:
- int31 ibm-pc:call:0x31/0x03/0x00 row 6 over: says CF is clear if successful; quote 3737-3738 has only CF set on error (true around: rbil61:INTERRUP.N 3734)
- int31 ibm-pc:call:0x31/0x03/0x01 row 5 over: says CF is clear if successful; quote 3784-3785 has only CF set on error (true around: rbil61:INTERRUP.N 3781)
- int31 ibm-pc:call:0x31/0x03/0x02 row 5 over: says CF is clear if successful; quote 3807-3808 has only CF set on error (true around: rbil61:INTERRUP.N 3804)

The three are the same shape: the row's sentence quotes the whole `Return:` block but its quote starts at `CF set on error`, one line below `Return: CF clear if successful`.

Written: `reader/reader.tsv`, `reader/times.tsv`. Nothing else edited.