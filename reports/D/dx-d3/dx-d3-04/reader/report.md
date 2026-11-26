SLICE dx-d3-04 (dictionary bda, 27 entries)

- Rows read: 72
- Closures read: 104
- Verdicts: 175 `ok`, 1 `over`

Not `ok`:

```
bda	ibm-pc:memory:0040:00D0	2	over	3047 stores buffer length and 2944 writes a remainder at buffer setup only; "as the transfer proceeds" needs the IRQ path (true around: src/ints/bios.cpp 2984-3001)
```

Files written: `reader/reader.tsv`, `reader/times.tsv`. No other file touched.