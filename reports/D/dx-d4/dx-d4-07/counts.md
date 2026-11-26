# dx-d4-07, the port entries 0330h-038Fh of the `ports` dictionary

## Entries

- Written: 30 of 30. `0x330..0x333`, `0x330..0x33F`, `0x334..0x337`, `0x338`, `0x338..0x33F`,
  `0x340`, `0x340..0x34F`, `0x340..0x357`, `0x340..0x35F`, `0x348..0x357`, `0x34C..0x34F`,
  `0x352`, `0x35A..0x35B`, `0x35F`, `0x360..0x367`, `0x360..0x36F`, `0x36B`, `0x36C`,
  `0x370..0x377`, `0x378`, `0x378..0x37A`, `0x378..0x37F`, `0x37C..0x37F`, `0x380..0x38C`,
  `0x380..0x38F`, `0x384..0x387`, `0x388..0x389`, `0x388..0x38B`, `0x388..0x38F`, `0x38C..0x38F`.
- Not written: none.
- Merged lines: none (no `merged.tsv`; every listed key is its own section of the list).

## Rows

- 316 rows: 199 `doc` (Ralf Brown's PORTS.B), 117 `dosbox-x` notes.
- Official lines claimed: 238 quoted ranges of `rbil61:PORTS.B`.
- Notes by `vs`: 61 `place`, 40 `extra`, 10 `differs`, 6 `absent`.
- Notes by subject: 61 `place`, 29 `read`, 27 `write`.
- Closures: none. The printer data store is told by a `place` note in entry `0x378..0x37A`
  that cites the whole chain (install, dispatch, `Write_PR`, the store).
- Quotes: 596, every one at the pin and stamped by the tool, none typed.

## Verdicts

Entries that carry a verdict class on a non-`is` doc row:

- `0x378..0x37A` (LPT): 1 `differs` (the status read returns 0DFh).
- `0x388..0x38F` (mc-soundmachine): 1 `differs` (038Bh read is the OPL's 0FFh) and 1 `differs`
  (0388h write is an OPL address latch).
- `0x380..0x38C` (2nd SDLC): 2 `differs` (0388h/038Ah/038Bh reads are the OPL's) and 1 `absent`
  (038Ch write).
- `0x352`, `0x370..0x377`, `0x35A..0x35B`, `0x340..0x357`, `0x378..0x37F`, `0x37C..0x37F`:
  `differs` on the read row and `absent` on the write row where the section states one.

## Callees

None added or changed. Every emulator note quotes its lines directly or goes through
`dosbox-x:` handlers the table already decides (`IO_ReadB` engine, `IO_WriteB` writes); no
region of emulator code is declared, so `cover` owes no callee item.

## Documents

The official document is Ralf Brown's list, already in the pinned corpus (`rbil61:PORTS.B`).
No datasheet was needed, none was downloaded, none is missing, no `NEEDS-OCR`.

## The emulator's map, as written

Every port of this slice is unclaimed in DOSBox-X's default machine except three paths, which
the entries state where they apply:

- 0378h-037Ah: the default `parallel1=printer`, `PARALLEL_Read`/`PARALLEL_Write` at the base
  and the printer's own register bodies.
- 0388h-038Bh: the AdLib/OPL handler (`sbtype=sb16`, `oplmode=auto`), installed on four ports
  from 0388h.
- 037Bh-037Fh, 038Ch-038Fh and the rest: the default handlers (read `0FFh`, write nothing).
