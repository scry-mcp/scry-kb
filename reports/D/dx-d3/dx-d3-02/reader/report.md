SLICE dx-d3-02 (lane dx-d3, dictionary `bda`, entries 0040:0050 through 0040:0087)

- rows read: 89
- closures read: 57
- verdicts: ok 144, over 2, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Not `ok`:

```
bda  ibm-pc:memory:0040:0050  row 1  over  adds "for the eight video pages"; 555-557 hold only the layout, title and Size: 8 WORDs (true around: MEMORY.LST 558-559)
bda  ibm-pc:memory:0040:0050  row 2  over  says "Each word holds ... on one video page"; 558-559 say positions "on each of eight video pages" and the word size is at 557 (true around: MEMORY.LST 557)
```

Both fixes are a wider quote of the same region: row 1 wants 555-559, row 2 wants 557-559. Files written: `reader/reader.tsv`, `reader/times.tsv`.