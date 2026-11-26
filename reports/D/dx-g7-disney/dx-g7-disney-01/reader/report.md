SLICE dx-g7-disney-01, dictionary `disney` (data, status and control ports).

Rows read: 25. Closures read: 15.

Verdicts: ok 37, over 3.

Every line that is not `ok`:

```
disney  disney:register:0x01  3   over   "after six control edges" is not in 286-294; the counter is at 254 (true around: src/hardware/disney.cpp:251-256)
disney  disney:register:0x02  11  over   the falling edge of 0x08 (251) and its counter (254) lie outside the quoted 261-266 (true around: src/hardware/disney.cpp:251-256)
disney  disney:register:0x02  16  over   411-422 show only control=0 at 416; the reset clause rests on DISNEY_Init's if (test == NULL), 465-471 (true around: src/hardware/disney.cpp:465-471)
```

Files written: `reader/reader.tsv`, `reader/times.tsv`. No other edit.