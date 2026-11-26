# wss slice dx-g10-wss-02

Dictionary: `wss` (Windows Sound System window / CS4231 codec), package
`/Users/marcos/.local/state/scry/kb-groups/lanes/dx-g10-wss/pkg/knowledge_rows/wss.json`.

## Entries

- Written: 4 (`0x1C`, `0x1D`, `0x1E`, `0x1F`), all of the slice's list.
- Not written: none.

## Rows

- `doc` rows: 13.
- `dosbox-x` notes: 6.

## Verdicts

Every `doc` row that is not `is` (9 rows) has one verdict class:

- `agrees` closures: 3 rows (`0x1D` row 3, `0x1E` row 3, `0x1F` row 3), 5 closure places.
- `differs` notes: 6.
- `absent`, `unfollowed`, `extra`: 0.

`0x1D` row 2 carries `state: undetermined` (the datasheet gives I29's bits as reserved).

## Coverage items

- `0x1C`: 37 items, open 0.
- `0x1D`: 19 items, open 0.
- `0x1E`: 25 items, open 0.
- `0x1F`: 25 items, open 0.

## Callees

None added or changed.

## Documents

- Used: `CS4231A.raw.txt` (Crystal Semiconductor CS4231A datasheet), already in the
  dictionary's document table as `maker-datasheet`, text `layer`, `pdftotext -raw`.
- Added: none. Missing: none. `NEEDS-OCR`: none.

## Header

Added to `official` for `CS4231A.raw.txt`: `3078-3095`, `3098-3103`, `3105-3110`,
`3115-3126`. The reset-state lines (`3096`, `3097`, `3104`, `3111`), like `3076-3077`
for I26/I27, stay undeclared, as the dictionary's earlier slices left every
"This register's initial state after reset is" line out of the declared programming model.

## Times

`times.tsv` holds two epochs. The first is the mtime of the first file this session wrote
(`writer/wss.json.bak`, 17:13:59); the session's own start was not captured before the work
began, so the first line is a lower bound on the elapsed time, not the start.
