# Counts, slice dx-d2-02 (dictionary `vectors`, DOSBox-X)

## Entries

Written: 22 of 22 listed, one entry per key, no ranged key and no `merged.tsv`.

- `ibm-pc:vector:0x16` keyboard
- `ibm-pc:vector:0x17` printer
- `ibm-pc:vector:0x18` diskless boot hook
- `ibm-pc:vector:0x19` bootstrap loader
- `ibm-pc:vector:0x1A` time
- `ibm-pc:vector:0x1B` control-break handler
- `ibm-pc:vector:0x1C` system timer tick
- `ibm-pc:vector:0x1D` video parameter table
- `ibm-pc:vector:0x1E` diskette parameters
- `ibm-pc:vector:0x1F` 8x8 graphics font
- `ibm-pc:vector:0x20` terminate program
- `ibm-pc:vector:0x21` DOS function calls
- `ibm-pc:vector:0x22` program termination addr
- `ibm-pc:vector:0x23` control-c handler
- `ibm-pc:vector:0x24` critical error handler
- `ibm-pc:vector:0x25` absolute disk read
- `ibm-pc:vector:0x26` absolute disk write
- `ibm-pc:vector:0x27` terminate and stay
- `ibm-pc:vector:0x28` DOS idle interrupt
- `ibm-pc:vector:0x29` fast console output
- `ibm-pc:vector:0x2A` network installation
- `ibm-pc:vector:0x2B` reserved

Not written: none.

The dictionary header was widened with this slice: its `title` and `covers` named
00h to 15h and now name 00h to 2Bh.

## Rows by party

| Party | Rows |
|---|---|
| `doc` | 48 |
| `dosbox-x` | 25 |
| Total | 73 |

Of the 48 `doc` rows, 25 are `on: is` and owe no verdict.

## Verdicts by class

| Class | Doc rows |
|---|---|
| `agrees` (closures) | 17 rows, 22 closures |
| `differs` | 3 |
| `absent` | 1 |
| `unfollowed` | 2 |

The emulator's notes besides the verdicts: 21 `place`.
One `structure` closure closes the body of the empty INT 2Ah handler.

## Callees

None added to `callees.json` and none changed. Two names were added to the
dictionary header's `engine` list, `DOS_25Handler_Actual` and
`DOS_26Handler_Actual`, because INT 25h and INT 26h hand their work to them and
the `unfollowed` verdicts on those rows need the table to leave them to the engine.

## Documents

None found and none missing: Ralf Brown's Interrupt List (already pinned, no
document table row needed for a list). No `NEEDS-OCR`.
