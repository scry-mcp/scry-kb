# Slice dx-d4-03, the dictionary `ports`

## Entries

- Written: 30 of the 30 keys of `entries.tsv`, ports 00E8h-016Fh.
- Not written: none.
- Merged keys: none. Every listed key is a section of its own in the list; for 00EBh the two
  sections of that same port (an Intel Triton write port and the dummy delay port) are held in
  the one entry the slice lists for it.
- Ports 0110h and 0120h are point entries the list names with four digits (`0x0110`); the tool's
  canonical key is `0x110`, so the two appear in `merged.tsv` mapped to their own entry, and no
  listed key is left uncovered by `slice_complete.py`.
- The PS/2 POS entry claims the register tables its own lines cite (P0492, the option-select
  bits of 0102h, and P0493, the C&T 64200 Wingine table that 0103h's cross-reference names).
- Key spelling: the tool's canonical one (`0xE8`, `0x100..0x107`), which `rows check` holds;
  `entries.tsv` spells the same numbers with four digits (`0x00E8`).

## Rows

- 188 rows: 63 `doc`, 125 `dosbox-x`.
- `doc` rows by subject: 45 `is`, 10 `read`, 8 `write`.
- Notes by class: 60 `place`, 43 `extra`, 11 `absent`, 11 `differs`.
- Verdict closures: none (`agrees`); 15 official lines closed `see-also`.

## Coverage

- `rows check --partial` (whole dictionary): exit 0, 1622 items, 0 open, 0 faults.
- `.claude/kb/slice_complete.py`: exit 0, "all entries written".

## Review

- `opt-postwork-auditor` (sonnet) read `rows review` of the 30 entries and reported two
  findings, both verified by reading the named lines and both fixed:
  - 00EDh's row said "write-only"; the list's legend (PORTS.A:24-28) reads `?W` as "always
    writable, readability unknown", so the row now says that and not the negation;
  - the PS/2 POS entry stopped its region before the P0492/P0493 tables its own quoted lines
    cite; the entry now claims both tables and writes their bits.

## Callees

- None added and none changed.

## Documents

- The official document is Ralf Brown's list, already in the tool: nothing found, added, or
  missing, and no `NEEDS-OCR`.
