SLICE dx-svc1-05 (dx, int31, 21 entries)

Rows read: 178
Closures read: 66
Verdicts: ok 243, over 1.

Not `ok`:

- `int31  ibm-pc:call:0x31/0x0B/0x02  row 4  over` — the sentence claims "CF is clear if successful", but its quote (rbil61:INTERRUP.N 4362-4363) has only "CF set on error" and the AX error code; the success clause is line 4359, quoted by row 3. (true around: rbil61:INTERRUP.N 4359)