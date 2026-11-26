SLICE dx-g10-wss-02 (wss:register:0x1C, 0x1D, 0x1E, 0x1F)

rows read: 19
closures read: 31 (28 structure, 3 agrees)

verdicts: ok 46, over 0, wrong 0, vs 4, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Not ok:

```
wss.json	wss:register:0x1C	row 5	vs	differs that shows no difference: row 2 is what the bits are for and 196-197/624-625 show playback's frequency and decode format from 0x08, which row 2 itself puts in I8; no cited line shows I28's bits unused
wss.json	wss:register:0x1C	row 6	vs	differs that shows no difference: row 3 is what S/M is for, closed on the store; 594 and 487-489 only store the byte and read it back and show no capture departing (the code reading the bit lies outside the entry)
wss.json	wss:register:0x1E	row 4	vs	differs that shows no difference: row 2 is what the bits are for, closed on the store; 594 and 487-489 store and return the byte and no line shows a capture base left unformed
wss.json	wss:register:0x1F	row 4	vs	differs that shows no difference: row 2 is what the bits are for, closed on the store; 594 and 487-489 store and return the byte and no line shows a capture base left unformed
```