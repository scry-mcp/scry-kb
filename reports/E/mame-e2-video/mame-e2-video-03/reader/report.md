SLICE mame-e2-video-03 — dictionary tms9928a (9 entries)

- Rows read: 63
- Closures read: 59 (27 `agrees`, 32 other closures: key, parent, dead, structure, layout, see-also, electrical)
- Verdicts: ok 117, over 5, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

Every line that is not `ok`:

| entry | row | verdict | evidence |
|---|---|---|---|
| tms9928a:register:0x00:write | 101 | over | the masking is line 251 `val &= Mask[reg]` and the array's name line 240, neither quoted; 241 alone is a brace list of numbers (true around: mame:src/devices/video/tms9928a.cpp:240-241, 251) |
| tms9928a:register:0x00:write | 104 | over | 242-247 hold the eight names; "four of which the document does not list" is in no cited line, and this entry's region only points to Section 2.3.2 (true around: datasheet:TMS9918.raw.txt:584-589) |
| tms9928a:register:0x01:write | 102 | over | 543-546 give only the masks 0x50 and 0x40; that 0x40 is BLANK is at 368 and that 0x10 is M1 at 271 with 242-247, none cited (true around: mame:src/devices/video/tms9928a.cpp:368, 271) |
| tms9928a:register:0x01:write | 104 | over | "0x80 is BIT 0" is in no cited line; 368, 211 and 550-551 give 0x40, 0x20, 0x02 and 0x01, and only 241's 0xfb keeps 0x80 while clearing 0x04 (true around: mame:src/devices/video/tms9928a.cpp:241) |
| tms9928a:register:0x00:read | 10 | over | "which means one overlapping pixel" is line 849, outside the quote 847-848 (true around: datasheet:TMS9918.raw.txt:848-849) |

Written to `reader/reader.tsv` and `reader/times.tsv`. No other file edited.