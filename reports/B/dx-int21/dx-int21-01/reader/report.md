SLICE dx-int21-01 (dictionary int21, 28 entries, all from `review-int21.txt`). Rows read: 277 (doc rows and dosbox-x rows). Closures read: 130 (agrees and unfollowed). Total verdict lines: 407, in `reader.tsv`, with `times.tsv` beside it.

Counts: ok 367, over 25, vs 4, agrees-no 8, unfollowed-no 3. wrong, party and unreadable: 0.

Every line that is not `ok`:

**over, redirection claim (7 rows).** The sentence says "so a redirected input/output reaches the call under DOS 1 too", but the lines show only a read or write on the STDIN or STDOUT handle with no version test. Nothing about redirection is in them.
- 0x01 row 10 (1200-1213)
- 0x02 row 10 (1214-1221)
- 0x06 rows 17 and 19 (1275-1284, 1258-1274)
- 0x07 row 8 (1286-1292)
- 0x08 row 9 (1293-1312)
- 0x09 row 10 (1313-1330)
- 0x0B row 9 (dos_ioctl.cpp 810-815)

**over, `place` rows that claim a link the quoted lines do not show (11 rows).** Both lines are labels or definitions; the call or switch that joins them is not quoted.
- 0x06 row 16: that DL=0xFF selects the input branch needs the `switch (reg_dl)` at 1257.
- 0x0B row 8: needs 1427.
- 0x0E row 8: needs dos.cpp 1469 and dos_files.cpp 373.
- 0x0F row 9: needs 1477.
- 0x10 row 6: needs 1485.
- 0x11 row 13: needs 1493.
- 0x12 row 7: needs 1498.
- 0x16 row 8: needs 1516.
- 0x14 row 11: needs 1508.
- 0x0C/0x01, /0x06, /0x07, /0x08 and /0x0A, row 4 each: "switch on AL inside its case 0x0c" needs 1443.

These are true around, and the fix is a wider quote. If a `place` row is meant to cite just the case label and the callee's definition, these 11 are not defects and the convention is the owner's to confirm.

**over, other (4 rows).**
- 0x0A row 12: lines 1336 and 1423 show only the initial 0 and the final store. "While the line is typed" and "whatever byte 01h held on entry" are true around 1331-1423, where `data+1` is written only at 1423 and never read.
- 0x0A row 15: lines 1346-1369 only set a flag. "How many cells and bytes the last one takes" is true around 1370-1391.
- 0x0C row 9: 1458 alone sets AL to 0. "For an AL that selects no input function" is true around 1456-1458.
- 0x0B row 8 is the one listed above.

**vs (4 rows).**
- 0x03 row 6: the lines read `serialports[0]`, the first serial port, as row 4 says. The departure (nothing read, AL unchanged) is not a difference from row 4.
- 0x04 row 8: the same case on the write side.
- 0x16 row 9: official lines 3023-3024 speak of the attribute the file is given, so replacing 0 by archive is a `differs` on row 6, not an `extra`.
- 0x14 row 13: official line 2989 speaks of 01h at end of data. Returning FCB_READ_NODATA also on a failed reopen, seek or read is a `differs` on row 4.

**agrees-no (8 closures).** In each, the cited line stores the value but the cited lines do not show the condition the row names.
- 0x0C agrees row 5: lines 1457-1459 omit the `default:` at 1456.
- 0x0F agrees row 4: the FFh store at 1480. The failure exits of DOS_FCBOpen (1477, 1479, dos_files.cpp 2201-2204) are not cited.
- 0x11 agrees row 5: the FFh store at 1494. The failure of DOS_FCBFindFirst (1493) is not cited.
- 0x12 agrees row 5: the FFh store at 1499. The failure of DOS_FCBFindNext (1498) is not cited.
- 0x13 agrees row 4: the FFh store at 1504. DOS_FCBDeleteFile is an engine callee and none of its body is cited.
- 0x16 agrees row 4: the FFh store at 1517. The failures of DOS_FCBCreate (2157) are not cited.
- 0x17 agrees row 6: the FFh store at 1522. DOS_FCBRenameFile is an engine callee and none of its body is cited.
- 0x14 agrees row 6: dos_files.cpp 2269 returns FCB_READ_PARTIAL with no condition. The conditions are at 2260 and 2268.

**unfollowed-no (3 closures).**
- 0x04 row 6 and 0x05 row 6: the whole case body stores no register and Putchar takes `reg_dl` by value, so this is the "nothing returned" case, an `agrees` with `nothing: true`.
- 0x09 row 2: line 1327 holds only the write. DS:DX as the string pointer is established by the entry's own lines 1316 and 1326, so it is an `agrees`.

A few `ok` rows still hold a judgement call. 0x01 row 11 (dos.echo under DOS 1) arguably overlaps official row 6, about echoing to standard output. 0x0B agrees rows 2 and 3 map the status function's false/true onto "no character available / available". I kept both as `ok`.