# dx-d3-04 counts

Slice: dx-d3, the 27 listed keys 0040:00BC through 0040:00F0 of the `bda` dictionary (kind
`memory`, scope `ibm-pc`). Written into
`/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d3/pkg/knowledge_rows/bda.json`; the 90
entries of the earlier slices are byte-identical to what they were before this slice.

## Entries

- Written: 27 of 27.
- Not written: none.
- `slice_complete.py` on the slice folder: exit 0, "all entries written".
- No key of this slice needed a ranged entry, so no `merged.tsv` was written.

The 27 keys:
0040:00BC, 0040:00C0, 0040:00C2, 0040:00CE, 0040:00D0, 0040:00D1, 0040:00D2, 0040:00D4,
0040:00D5, 0040:00D6, 0040:00D7, 0040:00D8, 0040:00D9, 0040:00DA, 0040:00DB, 0040:00DC,
0040:00DD, 0040:00DE, 0040:00DF, 0040:00E0, 0040:00E3, 0040:00E4, 0040:00E5, 0040:00E6,
0040:00EA, 0040:00EC, 0040:00F0.

## Rows

- Total rows: 72.
- By party: 41 `doc`, 31 `dosbox-x` (27 `place`, 4 `extra`).
- Quotes: 78.
- Closed official lines: 104 (50 `layout`, 31 `see-also`, 23 `version`).
- Longest row sentence: under the check's 30-word ceiling; no row was flagged.

## Verdicts

- `agrees`: 0.
- `differs`: 0.
- `absent`: 0.
- `unfollowed`: 0.

Why: every `doc` row of this slice is `on: is` (what the byte or word is), and a `memory`
entry's emulator side is its `place` row; the verdict rule binds the `doc` rows whose subject
is not `is`. The four `extra` notes are the only behaviour the emulator adds.

## Callees

- Added: none. Changed: none. `callees.json` was not edited.

## Documents

- Found: none needed. The official document of every `memory` entry of segment 0040h is Ralf
  Brown's Interrupt List, `MEMORY.LST` at the pinned `rbil61` source.
- Added to the document table: none.
- NEEDS-OCR: none.

## Notes on the variants

RBIL lists more than one use for several of these cells. Which one the entry is:
- 00C0: 1988 Phoenix 386 BIOS type-49 parameters (first listed); RESERVED, 14 bytes, `version`.
- 00D0: RESERVED, 32 bytes (first listed); Digiboard, EHD floppy and AMI EPP uses `version`.
- 00D7: EHD floppy drive-0 media state (first listed); the AMI EPP parallel-port-1
  capabilities that RBIL also files at 00D7h (separator at line 1480, MEM line naming
  00D7h) are closed `version`.
- 00E5: the AWARD v4.51PG drive-to-interface mapping is written, because it is the one
  variant of the cell that carries a bitfield table; the EHD floppy drive-2 type (first
  listed) is closed `version`. The old dictionary also named the AWARD variant here.
- All others: the first listed variant is the entry, the rest `version`.

## DOSBox-X

No BDA constant in `include/bios.h` covers 0x4BC through 0x4FF. The emulator does use five of
these bytes as private state of its Tandy DAC emulation: 0x4D0 (word, buffer length), 0x4D2
(word, delay, amplitude and record mark), 0x4D3 (byte, record flag), 0x4D4 (byte, buffer page,
0xFF at startup meaning a Tandy DAC was asked for) and 0x4D6 (dword, saved IRQ vector). Those
are the four `extra` notes (0xD3 has no entry of its own); every other cell carries only the
generic `place` row by which DOSBox-X reaches the data area.
