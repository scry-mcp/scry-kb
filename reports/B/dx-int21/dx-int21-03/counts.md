# Counts, slice dx-int21-03 (dictionary int21, INT 21h calls 0x33 to 0x42)

Measured after the audit fixes, with a script over the merged dictionary (`pkg/knowledge_rows/int21.json`), the entries of `ids.txt`.

## Entries
- Written: 28 (21 new, 7 brought from the pilot's seed to the current rules: 0x21/0x3C, 0x3D, 0x3E, 0x3F, 0x40, 0x41, 0x42).
- Not written: none.

## Rows by party (total 333)
- doc: 212  (of them `on: is`, owing no verdict: 62)
- dosbox-x: 121
- mame: 0

## Notes of dosbox-x by `vs`
- absent: 8
- differs: 28
- extra: 56
- place: 29

## Verdict closures (`differs` and `absent` are the notes above)
- agrees: 74
- agrees nothing: 3
- unfollowed: 49
- unseen (state items of dos.errorcode, countryNo): 31

## Callees added (add only; 15 lines, see callees-added.json) and engine names added (7, engine-added.json)
- Files of the table touched: callees.json (15 keys added), the header `engine` list of int21.json (7 names added).
- One of the 15 is a file-specific `writes` for `MEM_BlockWrite` in dos.cpp; the table's generic `none:copy` stays.

## Documents
- Official document: Ralf Brown's interrupt list (already in the sources); nothing found or added; no NEEDS-OCR.
