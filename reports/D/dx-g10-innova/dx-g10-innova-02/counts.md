# innova slice dx-g10-innova-02: counts

Listed keys: 4 (innova:register:0x1C, 0x1D, 0x1E, 0x1F).

## Entries

- Written: 2 entries, `innova:register:0x1C` and `innova:register:0x1D..0x1F`.
- The second covers listed keys 0x1D, 0x1E and 0x1F; the ranged key holds 0x1D, and
  `merged.tsv` records 0x1E and 0x1F against it.
- Not written: none.

## Rows

- By party: `doc` 5, `dosbox-x` 8, `mame` 0. Total 13.
- By subject: `is` 9, `read` 2, `write` 2.
- Notes by `vs`: `extra` 8 (all dosbox-x).

## Verdicts

- `agrees`: 1 verdict (entry 0x1C, row 3), 3 places.
- `differs`: 0. `absent`: 0. `unfollowed`: 0.

## Closures

- `agrees`: 3 (one verdict). `key`: 1. `structure`: 8.

## Official regions

- Added to the header: `625-636` of MOS6581.raw.txt, the ENV 3 section.
- The 12 lines are all claimed by the 5 `doc` rows; dictionary totals went from 212 to
  224 declared lines, all owned.

## Callees

- Added: `dosbox-x:readENV` -> `open`. None changed.

## Documents

- Used: `MOS6581.raw.txt`, already in the document table (maker-datasheet, text layer,
  `pdftotext -raw` 26.10.0).
- Added: none.
- NEEDS-OCR: none.
- The entry 0x1D..0x1F has no official document: the manual's register map ends at $1C;
  its five `searched` places are recorded in the entry.

## Check exit codes

- `rows check` whole dictionary: 0.
- `rows check --partial`: 0.
