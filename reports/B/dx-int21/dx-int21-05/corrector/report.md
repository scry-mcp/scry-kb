SLICE dx-int21-05 (INT 21h, calls 0x21/0x50 to 0x21/0x62).

FIXED 15 — every non-ok line of `reader.tsv` plus the comment on the 0x58 subfunctions:

- 0x5A row 6 (over): added the quote `dosbox-x:include/dos_inc.h:447` (`DOSERR_FILE_NOT_FOUND 2`) beside `dos_files.cpp 1328-1329`.
- 0x5A row 13 (over): the quote is now the whole body, `dos_files.cpp 1885-1896`, `1897-1908`, `1909-1915`, which reads no `reg_cx`.
- 0x5A row 16 (over): quote widened to `dos.cpp 2709-2710`.
- 0x5A closure `8455-8456` (vs): became doc row 18 (COMPAQ DOS 3.31 bug) and a `differs` note 19 over `dos.cpp 2709-2716`.
- 0x55 row 10 (vs): the extra deleted; every part of it is rows 2, 3 and 6, and the call stays closed by the agrees at `dos.cpp 2627`.
- 0x53 row 10 (over): quote widened with `dos.cpp 2595-2602`, the DPB writes.
- 0x5C row 15 (over): sentence trimmed to the share gate at `dos.cpp 2751-2754`; the network half lives in `DOS_LockFile`, an engine callee the entry does not follow.
- 0x5D/0x00 row 11 (vs): the extra now states only the eight-word layout and order.
- 0x5D/0x00 agrees 4 (agrees-no): the emulator region became `DOS_21Handler` case 0x5d (the AL=6 branch and the else parented to 0x5D/0x06 and 0x5D), so `2787` is a call and the verdict is `unfollowed`.
- 0x5E/0x00 agrees 5 (agrees-no): widened to `dos.cpp 2827-2833`, the blanks and the write.
- 0x60 row 20 (vs): the extra now states only the callee's name, quoted at `2897`.
- 0x60 agrees 4 (agrees-no): widened to the whole if/else, `2897-2903`.
- 0x60 closure `2032-2034` (vs): became doc row 23 (MS-DOS 7.00) with an `unfollowed` verdict over `DOS_Canonicalize` at `2897`.
- 0x50 agrees 2 (agrees-no): added the agrees at `2551`, the hand-off of `reg_bx`.
- Reader comment on 0x58/0x00-0x03: wrote the four entries (each with its official rows, a place note and verdicts); the family entry 0x21/0x58 stays and owns the shared lines.

KEPT 0.

CHECK int21: exit 0 (`check --partial`, 140 entries, 0 open, 0 faults; output in `corrector/check-int21.txt`). The callee table is unchanged.

ALSO CHANGED: no row no reader refuted was touched, except the structural part of the 0x5D/0x00 fix (its region shape, the only way the tool accepts the reader's required `unfollowed`). The second sweep over the slice's remaining agrees, unfollowed and negations found no other instance of the refuted slips.

QUESTIONS: one rule of the check looks wrong. An `unfollowed` cannot close a line of a `lines` region, because every item there is kind `list`, so a doc row whose behaviour goes through a callee the table leaves to another entry cannot be closed as unfollowed — the row 0x5D/00 row 4 ("the call returns what the function it calls returns") is exactly that case, and I had to redeclare the region as a case to express it.