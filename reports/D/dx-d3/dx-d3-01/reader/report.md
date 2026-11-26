SLICE dx-d3-01

rows read: 120
closures read: 59

verdicts: ok 174, over 1, vs 1, agrees-no 3

Not ok:

- `ibm-pc:memory:0040:0000`, agrees dosbox-x 2, agrees-no: bios.cpp 12687 also writes 10 to BIOS_COM1_TIMEOUT, which row 2 does not say.
- `ibm-pc:memory:0040:0002`, agrees dosbox-x 2, agrees-no: bios.cpp 12691 also writes 10 to BIOS_COM2_TIMEOUT, which row 2 does not say.
- `ibm-pc:memory:0040:0008`, agrees dosbox-x 2, agrees-no: bios.cpp 12708 also writes 10 to BIOS_LPT1_TIMEOUT, which row 2 does not say.
- `ibm-pc:memory:0040:000E`, row 4 (differs on row 1), vs: bios.cpp 12704-12719 is where a fourth store would be and does nothing, so the class is absent, not differs.
- `ibm-pc:memory:0040:0040`, row 3 (differs on row 2), over: "each tick" and the motor-off call are outside 6428-6431; true around dosbox-x:src/ints/bios.cpp:6319, 6432-6435.

Written: `reader.tsv` (179 judgements, one per row and closure) and `times.tsv` in the reader folder.