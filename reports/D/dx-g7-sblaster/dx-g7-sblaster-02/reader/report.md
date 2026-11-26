**SLICE** `dx-g7-sblaster-02` (dictionary `sblaster`): 41 rows read, 6 closures read (verdicts `agrees`).

Verdict counts over 47 lines: 42 `ok`, 5 `over`, 0 of any other.

Every line not `ok`:

- `0x39` row 2, `over` — "A write to register 0x39 sets the right line-in volume field" quotes only the map line 1821, which names the register; the write is the programming sequence at 1564-1566, not quoted (true around: datasheet:SBHWPG.raw.txt:1564-1566).
- `0x3A` row 2, `over` — same: 1876 names the register only (true around: datasheet:SBHWPG.raw.txt:1564-1566).
- `0x40` row 6, `over` — "on a card with no ESS chip that is not an SB16 a read returns 0x0A" quotes only `} else { ret=0xa;` (3113-3114); the two conditions are the enclosing ifs, uncited (true around: dosbox-x:src/hardware/sblaster.cpp:3093-3115).
- `0x80` row 2, `over` — the capture gives the header and the four IRQ labels but not which columns they occupy; "D3 to D0" is the table's layout, lost in the text (true around: dosbox-x:src/hardware/sblaster.cpp:2933-2938).
- `0x81` row 2, `over` — same for the six DMA labels: the bit positions D7, D6, D5, D3, D1, D0 are not in the captured lines (true around: dosbox-x:src/hardware/sblaster.cpp:2989-2996).

Files written: `reader/reader.tsv` and `reader/times.tsv`. Nothing else touched.