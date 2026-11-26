# dx-bios-05 counts

Slice: `dx-bios-05`, lane `dx-bios`, dictionary `int1a` (folder
`lanes/dx-bios/pkg/knowledge_rows`), emulator declared: dosbox-x.

## Entries

- Written: 2
  - `ibm-pc:call:0x1A/0xB1/0x0C` (pci write config word)
  - `ibm-pc:call:0x1A/0xB1/0x0D` (pci write config dword)
- Not written: none.

Both were absent from the dictionary and were added after `0x1A/0xB1/0x0B`, keeping the
file's key order. No existing entry was rewritten. The parent entry `0x1A/0xB1` already
closed the two case bodies (lines 3284-3289 and 3290-3295 of `src/ints/bios.cpp`) as
`parent` closures naming `0x1A/0xB1/0x0C` and `0x1A/0xB1/0x0D`; those owners now exist.

## Rows

- Rows written: 20 (10 per entry).
- By party: `doc` 12, `dosbox-x` 8, `mame` 0.
- Quotes: 30.

## Verdicts (dosbox-x)

- `extra`: 2 (one per entry: the write through the configuration ports).
- `differs`: 4 (2 per entry: CF always cleared, and AH never 87h).
- `place`: 2 (one per entry).
- `agrees` closures: 0. The two `differs` notes carry the whole case body, which is why no
  `agrees` was needed.
- A first draft gave each entry an eleventh row, "AH becomes 00h" as `extra`. The audit read
  it against official line 8859/8876 ("AH = status (00h,87h)") and found it wrong: that line
  speaks of the subject, so the note was not `extra`, and a verdict on doc row 3 would have
  added a second class beside the `differs` that row already has. The row was dropped; the
  agreeing half stays in the `differs` sentence, which is where the rules put it. The same
  shape remains in the sibling entries `0x1A/0xB1/0x08`, `0x09`, `0x0A` and `0x0B`, which
  this slice did not write.
- Every `doc` row whose subject is not `is` (rows 2 and 3 of each entry) has its verdict.
- The `engine` call `IO_WriteD` (the port 0CF8h selection, and for 0x0D the data write too)
  stays owed elsewhere: 1 item for 0x0C, 2 for 0x0D, as `rows cover` reports.

## Callees

- Decisions added: none. The table already held `IO_WriteD = engine`, `IO_WriteW = writes`
  and `CALLBACK_SCF = writes` for dosbox-x; both entries use them as they stand.
- Decisions changed: none.

## Documents

- Found: none needed. The official source is Ralf Brown's list, already pinned at
  `rbil61`; the two sections are `INTERRUP.E` logical lines 8851-8866 (AX=B10Ch) and
  8868-8883 (AX=B10Dh).
- Added to the document table: none. No datasheet was opened or needed: these are DOS/BIOS
  calls, whose official document is the list.
- NEEDS-OCR: none.

## Check

- `rows check --partial .../int1a.json` rc=0, 22 entries, 665 items, open 0, faults 0.

## Old dictionary against the lines

The old `scry-knowledge/1` entries for both keys agree with the lines where they go. Two
things the lines add and the old entry does not say: the register number must be a multiple
of 2 (0x0C) or of 4 (0x0D) below 0100h, and the stack/flags notes. No contradiction found.
