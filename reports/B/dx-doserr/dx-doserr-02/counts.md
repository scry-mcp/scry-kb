# Slice dx-doserr-02 (dictionary dos-errors, codes 116 to 255)

Entries written: 95 of 95 (ibm-pc:error:116 to ibm-pc:error:255, the keys of entries.tsv).
Entries not written: none.

Rows by party: doc 97, dosbox-x 0, mame 0 (not declared).
Row classes: 97 `is` (the list's own statements). No verdict is owed on an `is` row.
Rows per entry: one, except 181 (two: MS-DOS 7.0 line and DOS 5.0-6.0 line) and 188 (two: its own code and the list's note on codes 188 to 202).

Verdicts by class: agrees 0, differs 0, absent 0, unfollowed 0, notes extra 0, place 0.
Reason: DOSBox-X's only named error constants (DOSERR_*, include/dos_inc.h) stop at code 80 and
no DOS_SetError, errorcode or reg_ax assignment in src or include takes a value from 116 to 255
(searched with git grep at the pinned checkout). DOSBox-X does copy a Windows GetLastError() value
into the DOS error code (src/dos/drive_local.cpp, src/dos/dos_network2.h), so on a Windows host a
code in this range can appear; no note was written (see report).

Closures: version 5 (the NetWare4-only reading of a code that also has a DOS reading: 116, 160, 163, 164, 180),
elsewhere 14 (entries 189 to 202 hand lines 8361-8364 to the row of entry 188).

Callees added: none. callees.json untouched.
Documents found or missing: Ralf Brown's list only (already in place); none added; no NEEDS-OCR.
