SLICE dx-g10-innova-01 (innova, 13 entries).

Rows read: 69. Closures read: 23 (all `agree: dosbox-x`). Verdicts: 88 `ok`, 3 `over`, 1 `agrees-no`.

Every line that is not `ok`:

```
innova:register:0x04  row 6 (doc, is)  over
  351-359 say reset and lock at zero and reset the noise; "accumulator" and "shift register"
  appear nowhere in MOS6581.raw.txt (grep rc=1); they come from wave.cpp:107-110.

innova:register:0x04  agrees dosbox-x 2 -> row 6  agrees-no
  clears on test_next and assigns test=test_next (107-118,121) but no cited line shows
  test_next is bit 3; the mask is wave.cpp:97, "reg8 test_next = control & 0x08;".

innova:register:0x07..0x0D  row 1 (doc, is)  over
  474-475 stop at "with these exceptions:" and the sentence names them; the names are at
  476-480 (true around: datasheet:MOS6581.raw.txt:476-480).

innova:register:0x0E..0x14  row 1 (doc, is)  over
  481-483 stop at "with these exceptions:" and the sentence names them; the names are at
  484-488 (true around: datasheet:MOS6581.raw.txt:484-488).
```

Written to `reader/reader.tsv` and `reader/times.tsv`; nothing else was touched.