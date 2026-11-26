SLICE dx-g7-gus-02 (dictionary `gus`, scope `ibm-pc`), read against the GUS Lowlevel ToolKit capture and the DOSBox-X tree at its pin.

Rows read: 91. Closures read: 36 (34 `agrees`, 2 `unfollowed`). Entries: 21.

Verdicts: ok 124, over 2, vs 1.

Not `ok`:

```
gus	ibm-pc:register:0x0D	2	over	1253-1265 and 1277-1281 give bits 0-2 but never say the whole byte is stored; the region marks bit 7 (READ) at 1291 and gus.cpp:332 keeps only seven bits.
gus	ibm-pc:register:0x0D	3	over	1267-1271 and 1283-1287 give bits 3-5 but never say the byte is stored; bit 7 is (READ) at 1291 and gus.cpp:332 masks it out.
gus	ibm-pc:register:0x45	4	vs	961 and 969 label bits 1 and 5 Reserved (Set to 0), so an official line speaks of the subject and the note is a differs on row 2.
```

Files written: `reader/reader.tsv`, `reader/times.tsv`. No other edit.