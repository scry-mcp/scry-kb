# pci_bus, slice dx-g10-pci_bus-01

## Entries

Written: 16 entries, covering all 28 keys of `entries.tsv` (slice_complete.py: "all entries written").
No `merged.tsv`: every listed key falls inside its covering entry's key range.

| entry key | name | listed keys it covers |
|---|---|---|
| 0xCF8 | address port | 0xCF8 |
| 0xCFC..0xCFF | data port | 0xCFC, 0xCFD, 0xCFE, 0xCFF |
| 0x00..0x01 | vendor id | 0x00 |
| 0x02..0x03 | device id | 0x02 |
| 0x04..0x05 | command register | 0x04, 0x05 |
| 0x06..0x07 | status register | 0x06, 0x07 |
| 0x08 | revision id | 0x08 |
| 0x09..0x0B | class code | 0x09, 0x0A, 0x0B |
| 0x0C | cache line size | 0x0C |
| 0x0D | latency timer | 0x0D |
| 0x0E | header type | 0x0E |
| 0x10..0x13 | base address 0 | 0x10, 0x11, 0x12, 0x13 |
| 0x3C | interrupt line | 0x3C |
| 0x40 | voodoo init enable | 0x40 |
| 0x41..0x43 | voodoo revision id | 0x41, 0x42, 0x43 |
| 0x4C | voodoo status read | 0x4C |

Not written: none.

## Rows

67 rows: 45 of `doc`, 22 of `dosbox-x` (the only emulator this dictionary declares).

`doc` rows by subject: `is` 28, `read` 14, `write` 3.
Emulator notes by `vs`: `extra` 19, `place` 2, `differs` 1.

Closures: 42 `agrees`, 3 `see-also`.

## Documents

No datasheet was needed. The official source is Ralf Brown's list, already in the tool:
- `rbil61:PORTS.C` 364-381, PCI configuration mechanism 1.
- `rbil61:INTERRUP.E` 2527-2571, table 00878 of PCI configuration data, and the 00879, 00880, 00882 bit tables.
- `rbil61:INTERRUP.E` 69-70, 567, 1192, table 00732 of PCI vendor IDs.

Found or added to the document table: none. No capture, no NEEDS-OCR.

## Callees

Decisions added or changed: none. Every coverage region is a section of lines, and every
closure lies inside a declared region, so no callee decision was owed.
