# pci_bus, slice dx-g10-pci_bus-02

## Entries written: 4, covering the 9 listed keys

| entry key | name | listed keys it covers |
|---|---|---|
| `0x4D..0x4F` | SST status read | 0x4D, 0x4E, 0x4F |
| `0x54..0x57` | SST oscillator counter | 0x54, 0x55, 0x56, 0x57 |
| `0xC0` | SST PCI enable | 0xC0 |
| `0xE0` | SST PCI disable | 0xE0 |

The first two are ranged entries: one case group and one code path serve the keys, and the
list's line for the area speaks of all of them at once. `merged.tsv` records the nine listed
keys and the entry that carries each.

`0x4C` (SST status read, the first byte of the same case group) is slice dx-g10-pci_bus-01's
entry and was not touched.

## Entries not written: none of this slice

## Rows by party

- `doc` (Ralf Brown's list, INTERRUP.E line 2571): 8 rows, 4 of them `on: is` and owing no
  verdict.
- `dosbox-x` (`pci_bus.cpp`): 5 notes, all `vs: extra`.
- total: 13 rows, 19 quotes.

The `doc` rows rest on one line: "40h 48 DWORDs varies by device". It is the line the
dictionary's other device-specific registers already rest on (slice 01's `0x40`, `0x41..0x43`
and `0x4C`).

## Verdicts by class

- `agrees`: 4 verdicts (one per entry, on the read row), carried by 11 closures:
  `0x4D..0x4F` 2, `0x54..0x57` 5, `0xC0` 2, `0xE0` 2.
- `differs`: none.
- `absent`: none.
- `unfollowed`: none.

## Callees added: none

The four entries use line-range regions, so no call is read as an item and the callee table
was not touched.

## Documents found or missing

No capture in the document table covers the 3dfx Voodoo (SST) configuration registers: the
table names no 3dfx document and none was added. The dictionary's official source for this
area is Ralf Brown's list, and the entries here follow the shape the 16 entries of slice 01
already use. No NEEDS-OCR.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review` of the four entries.
Three findings:

- `0x54..0x57` row 102: the quote began at line 325 and the sentence named 54h, which is the
  `case` label at 324. Fixed: the quote is now 324-328.
- `0x54..0x57` row 101: "oscillator_ctr in bits 0-15" rested on a width no quoted line
  showed. Fixed: the quote of the two `uint16_t` members at 245-246 was added.
- The `agrees` on the read row shows the returned value but not the word "varies by device"
  in so many lines. Left as it stands: the returned `config[regnum]` is the device's own
  array, and this is the same closure the dictionary's other 15 entries use; changing it
  would make these four disagree with the rest of the file.

## Parking lot

No defect met that this slice could not fix.
