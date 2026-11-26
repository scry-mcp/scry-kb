# Slice dx-int10-04, counts

Measured on the merged dictionary at its final state, with the command that produced each
figure.

## Entries

- Written: 22, all of them.
  `0x10/0x51`, `0x10/0x51/0x00`, `0x10/0x51/0x01`, `0x10/0x52`, `0x10/0x52/0x00`,
  `0x10/0x52/0x01`, `0x10/0x82`, `0x10/0x82/0x00`, `0x10/0x83`, `0x10/0x83/0x00`,
  `0x10/0x85`, `0x10/0x88`, `0x10/0xDB`, `0x10/0xF0` to `0x10/0xF5`, `0x10/0xFA`,
  `0x10/0xFE`, `0x10/0xFF`.
- Not written: none.

## Rows

From a count of each row's `of` over the 22 entries of the dictionary
(`python3` over `pkg/knowledge_rows/int10.json`).

- `doc`: 81
- `dosbox-x`: 79
- Total: 160

Doc rows by subject: `is` 29, `in` 34, `out` 17, `when` 1.

## Verdicts

Notes by `vs`, over the same 22 entries:

- `extra`: 47
- `place`: 22
- `absent`: 6
- `differs`: 4

Closures by reason (the verdict closures plus the official lines' closures):

- `agrees`: 29
- `unfollowed`: 20
- `parent`: 14
- `key`: 15
- `see-also`: 15
- `structure`: 2
- `version`: 2
- `layout`: 1
- `preamble`: 1

## Callees

Decisions added to `callees.json` in this slice, one per callee, none of them changing a
decision that was already there:

- `open`: `INT10_EGA_RIL_ReadRegister`, `INT10_EGA_RIL_WriteRegister`,
  `INT10_EGA_RIL_ReadRegisterRange`, `INT10_EGA_RIL_WriteRegisterRange`,
  `INT10_EGA_RIL_ReadRegisterSet`, `INT10_EGA_RIL_WriteRegisterSet`,
  `INT10_EGA_RIL_GetVersionPt`
- `engine`: `EGA_RIL`, `SetVTRAMChar`, `GetKanjiAttr`, `GetGaijiSeg`, `GetTextSeg`,
  `WriteCharTopView`
- `none:accessor`: `GetTrueVideoMode`

The dictionary header's `engine` list gained the same six names, which the check requires
before it reads an `engine` decision.

## Documents

- The 15 entries with a Ralf Brown section quote `rbil61:INTERRUP.A` or `INTERRUP.B` at the
  pin; all of them were in the document table already. No document was found or added.
- The 7 entries with no official section are `source: emulator` with `searched`: the four
  family dispatches (`0x51`, `0x52`, `0x82`, `0x83`, whose two variants each have a section but
  the dispatch itself has none) and the three calls the list does not carry at all (`0x85`,
  `0x88`, `0xDB`). No `NEEDS-OCR`.

## Check

`rows check --partial` on `pkg/knowledge_rows/int10.json`: exit 0,
`TOTAL entries 104, items 4750, open 0, faults 0`.
