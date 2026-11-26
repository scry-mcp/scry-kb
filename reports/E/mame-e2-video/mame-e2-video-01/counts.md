# mame-e2-video-01, dictionary hd44780

## Entries

- Written: 8 of 8, one per instruction of the HD44780U with RS = 0.
  - `hd44780:command:0x01` Clear Display
  - `hd44780:command:0x02..0x03` Return Home (listed as 0x02; the code is 0000 001x with DB0 marked no effect, so the range holds 0x02 and 0x03)
  - `hd44780:command:0x04..0x07` Entry Mode Set
  - `hd44780:command:0x08..0x0F` Display On/Off Control
  - `hd44780:command:0x10..0x1F` Cursor or Display Shift
  - `hd44780:command:0x20..0x3F` Function Set
  - `hd44780:command:0x40..0x7F` Set CGRAM Address
  - `hd44780:command:0x80..0xFF` Set DDRAM Address
- Not written: none. `merged.tsv` is not needed: the only listed key whose entry key is a range (0x02) lies inside `0x02..0x03`, which needs no line.

## Rows

- 60 rows: 54 `doc`, 6 `mame`.
- `doc` by subject: 36 `is`, 18 `write`.
- `mame` notes by class: 4 `extra`, 2 `differs`.
- Closures: 33. 17 `agrees` places of MAME (one of them marked `nothing`), 8 `key` of the document, 8 `structure` of MAME.
- Official lines declared: 124, all owned by an entry, none unowned.

## Verdicts by class (on the 18 non-`is` doc rows)

- `agrees`: 17 places over 16 rows, covering the write rows of every instruction except two; one is `nothing` (clear display leaves S unchanged).
- `differs`: 2. Entry mode (MAME also shifts the display after a CGRAM write) and cursor/display shift (MAME moves the visible text the opposite way).
- `absent`: 0.
- `extra`: 4 emulator-only notes (busy-flag timing after clear display, the active RAM and direction return home also sets, the address-counter corrections after function set and after set DDRAM).

## Callees

- Added: `mame:update_ac` = `writes`, `mame:shift_display` = `writes` (both change the state a row is about: the address counter and the display shift). No existing decision changed.

## Documents

- Used: `HD44780.raw.txt`, Hitachi HD44780U (LCD-II) Rev. 0.0, the PDF's text layer (pdftotext -raw 26.10.0).
- Added to `pkg/knowledge_index/datasheets.json` with its public URL, a Wayback copy of the same bytes, the PDF digest and the capture digest.
- No `NEEDS-OCR`; no document from `unreadable.txt`.

## Check

- `rows check --partial <dictionary>`: exit 0, 8 entries, 212 items, 0 open, 0 faults.
- Red control: the `agrees` of return home row 2 removed in place; the same command exited 1 with "row 2 has no verdict of mame"; restored from a copy, exit 0.
- `rows quote --stamp`: exit 0.
- `slice_complete.py`: exit 0, "all entries written".

## Notes on the source

- The Table 6 execution-time cells of this capture are faithful: checked with `pdftotext -layout` on the same PDF, Return home is 1.52 ms, the short instructions 37 us, and Clear display's cell is empty. The busy-flag notes were withdrawn for the seven instructions the document times, because the document speaks of that subject and MAME's cycle count agrees only through arithmetic the dictionary does not fix; the clear-display note stays, the table giving it no time.
- The capture's page-number lines, the Table 6 legend and the execution-time cells are left out of the declared programming model.
