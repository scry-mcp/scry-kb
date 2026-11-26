# dx-int21-02 counts

Measured with a script over `int21.json` (the 28 entries of `entries.tsv`) after the last fix.

## Entries
- Written: 28 of 28 (0x21/0x15, 0x18 to 0x32 as listed in `entries.tsv`).
- Not written: none.
- Seed: none of this slice's entries was in `seed/`, so all 28 were written from the lines.

## Rows by party
- doc: 252 (of which 111 are `on: is`, owing no verdict)
- dosbox-x: 87

## DOSBox-X notes by `vs`
- place 28, extra 39, differs 19, absent 1

## Verdicts on the non-`is` doc rows (one class per row)
- agrees only: 67 rows
- unfollowed only: 54 rows
- differs: 19 rows
- absent: 1 row

## Closures
- agrees 94 (2 with `nothing`), unfollowed 62, key 56, see-also 30, version 23, layout 13, structure 11, build 4, parent 4, preamble 28

## Callees added: 51 lines of `callees.json` (list in the report), 14 names added to the header `engine` list

## Documents
- Official document for every entry: Ralf Brown's list (already present). Nothing added to the document table, no NEEDS-OCR.

## Audit
- One read-only audit (sonnet) over the 28 entries: 21 findings, all fixed: a sentence narrowed, a two-halved row split, a verdict class changed, or (0x29 row 5, AL=00h) the line that initialises the result cited.
