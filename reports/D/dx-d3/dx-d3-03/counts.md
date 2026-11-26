# dx-d3-03 counts

Slice: dx-d3, entries 0040:0088 through 0040:00B9 of the `bda` dictionary (30 listed keys).
Written into `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d3/pkg/knowledge_rows/bda.json`.

## Entries

- Written: 30 of 30.
- Not written: none.

The 30 listed keys:
0040:0088, 0040:0089, 0040:008A, 0040:008B, 0040:008C, 0040:008D, 0040:008E, 0040:008F,
0040:0090, 0040:0091, 0040:0092, 0040:0093, 0040:0094, 0040:0095, 0040:0096, 0040:0097,
0040:0098, 0040:009C, 0040:009F, 0040:00A0, 0040:00A1, 0040:00A2, 0040:00A4, 0040:00A8,
0040:00AC, 0040:00B0, 0040:00B4, 0040:00B5, 0040:00B6, 0040:00B9.

No key of this slice was merged into a ranged entry, so no `merged.tsv` was written.

## Rows

- Total rows: 142.
- By party: 106 `doc`, 36 `dosbox-x`.
- Quotes: 144. Closed official lines: 163 (of MEMORY.LST, inside the entries' regions).
- Longest row sentence: 28 words (the check's ceiling is 30).

## Verdicts

- `agrees`: 0.
- `differs`: 0.
- `absent`: 0.
- `unfollowed`: 0.
- `place` notes: 30.
- `extra` notes: 6.

Why no verdicts: every `doc` row of these entries is `on: is` (what the byte or word is),
and a memory kind's emulator side is its `place` row; the amendment's verdict rule binds the
doc rows whose subject is not `is`. The `extra` notes record what DOSBox-X does that the list
does not speak of: its own wait-flag machinery at 0x498/0x49C/0x4A0/0x4A1, its temp flag byte
at 0x4A1, and the single cylinder store at 0x494 that serves both drive bytes.

## Callees

- Added: none.
- Changed: none.
`callees.json` was not edited.

## Documents

- Found: none needed. The official document of every `memory` entry of segment 0040h is Ralf
  Brown's Interrupt List, MEMORY.LST, already in the source set (`rbil61`).
- Added to the document table: none.
- NEEDS-OCR: none.

## Notes on the sources

- DOSBox-X is at the pinned checkout; its addresses come from `include/bios.h`. The
  behavioural lines quoted are `src/ints/bios.cpp` (the INT 15/AH=86h and RTC wait handling)
  and `src/hardware/floppy.cpp` (the cylinder and data-rate stores into the BDA).
- Sections of MEMORY.LST that belong to another product (the Olivetti EGA capabilities byte,
  the Olivetti Quaderno countdown clock, the HP 100LX display control bits, the 3363 optical
  disk pointer, the 1988 Phoenix type-48 parameters, the Tandy BIOS flags, the Tseng ET4000
  note) are closed `version`, never written as rows of the entry's own cell.
- Eight entries whose byte DOSBox-X has no constant for (009F, 00A4, 00AC, 00B0, 00B4, 00B5,
  00B6, 00B9) carry the same `place` row: the BDA base macro by which DOSBox-X reaches the
  area. It is the honest placement the memory kind requires; see QUESTIONS in the report.
