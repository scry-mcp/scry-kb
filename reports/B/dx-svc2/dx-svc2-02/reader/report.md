SLICE dx-svc2-02 (dictionary int33), 28 entries, 0x33/0x00/0x1C to 0x35, 0x4D and 0x6D.

Rows read: 284. Closures read: 30 (all `agrees`; the two `unfollowed` closures are included in that count: 28 `agrees`, 2 `unfollowed`).

Verdicts, counted over the 314 lines in `reader.tsv` (284 rows plus 30 closures):

| Verdict | Count |
|---|---|
| ok | 293 |
| over | 14 |
| vs | 3 |
| agrees-no | 4 |
| wrong | 0 |
| party | 0 |
| unfollowed-no | 0 |
| unreadable | 0 |

I checked line numbers against the pinned DOSBox-X `mouse.cpp` (`git show` of the commit in `shared.py`). The working checkout is at a different commit, so I did not use it.

Every line that is not `ok`:

- **0x1D row 7, over.** Line 1528 shows only `mouse.page = 0;`, not that it is inside Mouse_AfterNewVideoMode (true around: mouse.cpp:1398-1545).
- **0x1D agrees dosbox-x 4, agrees-no.** The row says the cursor is displayed on the page. Line 2001 only stores `mouse.page`, so the lines do only part.
- **0x1F row 8, over.** "keeps the 001Fh it held on entry" is not shown by 2006-2014 (true around: mouse.cpp:1598, 2006).
- **0x1F row 11, vs.** It is filed `differs` against row 4 (restore vectors), but the `mouse.hidden_at` store at line 2012 differs from nothing in that row. It should be `extra`.
- **0x20 row 6, over.** "keeps the 0020h it held on entry" is not shown (true around: mouse.cpp:1598, 2015).
- **0x21 row 7, over.** "AX keeps the 0021h it held on entry" is not shown by 2019-2031 (true around: mouse.cpp:1598, 2019).
- **0x21 rows 8, 9, 10, 11, over.** Lines 1549 and 1345-1349, 1551-1560, 1562-1569 and 1572-1575 do not show they are inside Mouse_Reset (true around: mouse.cpp:1546-1576).
- **0x21 row 11, over (second reason).** "handler call mask" and "in-handler flag" are readings of `sub_mask` and `in_UIR` that the lines do not state (true around: mouse.cpp:1907, 2289).
- **0x23 row 5, over.** Lines 2050 and 1527 do not show "what the set language call stored" or the function Mouse_AfterNewVideoMode (true around: mouse.cpp:2047 and 1398-1545).
- **0x25 row 18, over.** Line 1531 does not show the function Mouse_AfterNewVideoMode (true around: mouse.cpp:1398-1545).
- **0x26 row 8, over.** Line 1532 does not show the function Mouse_AfterNewVideoMode (true around: mouse.cpp:1398-1545).
- **0x26 row 9, vs.** It is filed `extra`, but official lines 5764 and 5765 ("maximum virtual X (for current video mode)") speak of the subject, so it should be `differs` or `place`. The function name is also not in lines 1412-1417.
- **0x27 row 8, over.** Lines 1525-1526 do not show the function Mouse_AfterNewVideoMode (true around: mouse.cpp:1398-1545).
- **0x27 agrees dosbox-x 2 and 3, agrees-no.**
  - Row 2 is "screen-mask value, or hardware cursor scan-line start for v7.02+". Row 3 is the cursor-mask value or the scan-line stop, with the same "or" for v7.02+.
  - Lines 2084 and 2085 store only `textAndMask` and `textXorMask`. There is no version choice and no scan-line value, so each does one half.
- **0x2A row 9, over.** Lines 1392 and 2535 do not show the functions Mouse_BeforeNewVideoMode and MOUSE_Startup (true around: mouse.cpp:1386-1393 and 2431-2536).
- **0x2A row 10, over.** Lines 1517-1518 do not show the function Mouse_AfterNewVideoMode (true around: mouse.cpp:1398-1545).
- **0x31 row 9, vs.** It is filed `differs` against row 7 (default max = absolute maximum), but lines 1412-1417 show no difference. The entry's own case 0x26 returns the same `max_x`/`max_y`. The function name is not in the lines either.
- **0x31 agrees dosbox-x 6, agrees-no.** The row says the values are those set by AX=0007h and AX=0008h. Lines 2135-2138 only return the fields. The missing code is the stores at mouse.cpp:1725-1726 and 1794-1795.

On the `over` verdicts about function names (Mouse_AfterNewVideoMode, Mouse_Reset): I applied the reader mandate literally, which says to use no knowledge that is not in the quoted lines. If the project accepts that the region ownership shown in the review implies the function, those rows (about 10 of the 14) can be dismissed together. In each case the wider quote is the fix.

Files are in `reader/`: `reader.tsv` and `times.tsv`. I started `times.tsv` after `reader/` already held the harness's own start time, so the start line is the first line of my run. The pinned source copy I made in /tmp is removed.