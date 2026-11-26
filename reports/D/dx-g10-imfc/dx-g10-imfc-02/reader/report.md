SLICE dx-g10-imfc-02

Rows read: 19 (five entries, 3 + 4 + 4 + 4 + 4). Closures read: 0 (these entries carry no `doc` row, so no `agrees`/`unfollowed` verdict; only a `closed ... as structure` item at imfc.cpp:3744, which states no behaviour to test).

Verdicts: ok 14, over 5, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0.

Not ok:

```
imfc  imfc:register:0x60..0x6F  3  over  5204-5216 and 4634-4642 show a ROM-address routine calling m_ya2151's register_w and data_w; neither "Z80" nor "OPP" appears (Z80 true around: src/hardware/imfc.cpp:8-10; no line of the source or the document names an OPP)
imfc  imfc:register:0x80..0x8F  4  over  5204-5216 and 4634-4642 show a ROM-address routine calling m_ya2151's register_w and data_w; neither "Z80" nor "OPP" appears (Z80 true around: src/hardware/imfc.cpp:8-10; no line of the source or the document names an OPP)
imfc  imfc:register:0xA0..0xAF  4  over  5204-5216 and 4634-4642 show a ROM-address routine calling m_ya2151's register_w and data_w; neither "Z80" nor "OPP" appears (Z80 true around: src/hardware/imfc.cpp:8-10; no line of the source or the document names an OPP)
imfc  imfc:register:0xC0..0xCF  4  over  5204-5216 and 4634-4642 show a ROM-address routine calling m_ya2151's register_w and data_w; neither "Z80" nor "OPP" appears (Z80 true around: src/hardware/imfc.cpp:8-10; no line of the source or the document names an OPP)
imfc  imfc:register:0xE0..0xEF  4  over  5204-5216 and 4634-4642 show a ROM-address routine calling m_ya2151's register_w and data_w; neither "Z80" nor "OPP" appears (Z80 true around: src/hardware/imfc.cpp:8-10; no line of the source or the document names an OPP)
```

Files written: `reader/reader.tsv` (19 verdicts) and `reader/times.tsv`.