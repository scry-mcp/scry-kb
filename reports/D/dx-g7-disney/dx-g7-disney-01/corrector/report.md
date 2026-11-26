SLICE: dx-g7-disney-01, dictionary `disney` (data, status and control ports). Three entries, all listed.

FIXED: 3

- `disney:register:0x01` row 3 (`over`): added quote `dosbox-x:src/hardware/disney.cpp:251-259` beside `286-294`. Line 254 counts the falling edge of control bit 0x08 and 256 tests it past five, so "after six control edges" now sits in the cited lines that set the threshold the read tests at 287.
- `disney:register:0x02` row 11 (`over`): added the same quote `251-259` beside `261-266`; the edge at 251, its counter at 254 and the queueing at 261-266 are all cited.
- `disney:register:0x02` row 16 (`over`): added quote `465-471` beside `411-422`; `DISNEY_Init`'s `if (test == NULL)` shows the constructor runs once, so the reset clause has its line, with 416 showing the control byte zeroed in that constructor.

KEPT: 0.

CHECK:
- `disney`: `rows check --partial` exit 0 (TOTAL entries 3, items 103, open 0, faults 0; the 0x00 entry has 1 item owed elsewhere and 0x02 has 3, as before). `rows quote --stamp` exit 0, two digests written.

ALSO CHANGED: none. I re-read every other row against its lines with the reader's three complaints in mind (the counter, the falling edge, the once-only construction): the other rows that mention six edges or a counted threshold (`0x00` row 4, `0x02` rows 9 and 10) already quote the counting lines, no row carries an `agrees` or `unfollowed`, and the remaining negations and `extra` notes are backed by their quotes as they stand.

QUESTIONS: none.