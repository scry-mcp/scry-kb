# dx-d3-02 counts

Slice: dx-d3, entries 0040:0050 through 0040:0087 of the `bda` dictionary (30 listed keys).
Written into `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d3/pkg/knowledge_rows/bda.json`.

## Entries

- Written: 30 of 30.
- Not written: none.

The 30 listed keys:
0040:0050, 0040:0060, 0040:0062, 0040:0063, 0040:0065, 0040:0066, 0040:0067, 0040:0069,
0040:006B, 0040:006C, 0040:0070, 0040:0071, 0040:0072, 0040:0074, 0040:0075, 0040:0076,
0040:0077, 0040:0078, 0040:0079, 0040:007A, 0040:007B, 0040:007C, 0040:007D, 0040:007E,
0040:007F, 0040:0080, 0040:0082, 0040:0084, 0040:0085, 0040:0087.

No key of this slice was merged into a ranged entry, so no `merged.tsv` was written.

## Rows

- Total rows: 89.
- By party: 59 `doc`, 30 `dosbox-x`.
- Quotes: 91. Closed official lines: 57.
- Longest row sentence: 30 words (the check's ceiling).

## Verdicts

- `agrees`: 0.
- `differs`: 0.
- `absent`: 0.
- `unfollowed`: 0.
- `place` notes: 30 (one per entry).
- `extra` notes: 0.

Why no verdicts: every `doc` row of these entries is `on: is` (what the byte or word is),
and a memory kind's emulator side is its `place` row. The amendment's table for `memory`
lists "the handler's case, the define, the installing line" as the emulator's region, and the
dictionary's other 30 entries (slice dx-d3-01) were written the same way.

## Callees

- Added: none.
- Changed: none.
`callees.json` was not edited.

## Documents

- Found: none needed. The official document of every `memory` entry of segment 0040h is Ralf
  Brown's Interrupt List, MEMORY.LST, already in the source set (`rbil61`) and already the
  document the dictionary's earlier slice used.
- Added to the document table: none.
- NEEDS-OCR: none.

## Notes on the sources

- DOSBox-X is at the pinned checkout; its addresses come from `include/bios.h`, and the one
  behavioural line quoted is `src/ints/bios.cpp` (the default IRQ handler's store at 0x46B).
- Lines of MEMORY.LST that belong to another BIOS or another product (WD1002-27X SuperBIOS,
  V20-XT-BIOS, DR-OpenDOS) are closed `version`, never written as rows of the IBM cells,
  except the documented second meaning of 0040:0067 (reset restart address), which is a doc
  row because the list presents it as the same cell on machines that use it.
