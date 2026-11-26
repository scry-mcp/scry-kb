**SLICE**: dx-g10-pci_bus-02 (dictionary `pci_bus`, lane dx-g10-pci_bus, DOSBox-X).

**WRITTEN**: 4 entries, 13 rows, covering all 9 listed keys.
- `0x4D..0x4F` "SST status read", 3 rows (2 doc, 1 note): the three case labels share one body that logs `SST ParseReadRegister STATUS` and returns the stored byte.
- `0x54..0x57` "SST oscillator counter", 4 rows (2 doc, 2 notes): on a device with ID 2 or more the four registers return the bytes of `oscillator_ctr` (bits 0-15) and the low 12 bits of `pci_ctr` (bits 16-27); reading 54h increments the first and decrements the second.
- `0xC0` "SST PCI enable" and `0xE0` "SST PCI disable", 3 rows each: a guest write calls `VOODOO_PCI_Enable(true/false)`.
- The 9 listed keys are recorded in `merged.tsv` against their covering entries. `0x4C` belongs to slice 01 and was left untouched.

**NOT WRITTEN**: none.

**CHECK**: `rows check pci_bus.json --partial` exit 0 (20 entries, 383 items, 0 open, 0 faults). The same file without `--partial` also exits 0. The audit (`opt-postwork-auditor`, sonnet) raised three findings: two stood and were fixed (row 102 of `0x54..0x57` quoted from 325 and named 54h, whose `case` label is 324; row 101 stated a bit width no quoted line showed, so the two `uint16_t` declarations at 245-246 were added). The third, that the `agrees` on the read row shows the returned value but not the words "varies by device", was left: the returned `config[regnum]` is the device's own array and this is the same closure the dictionary's other 15 entries use.

**DOCUMENTS**: none found, added or missing. The document table holds no 3dfx/Voodoo capture, and these registers rest on Ralf Brown's line for the 40h-FFh area ("40h 48 DWORDs varies by device"), the same line the dictionary's other device-specific registers already rest on. No NEEDS-OCR.

**OLD ENTRY WRONG**: no old dictionary was supplied for this slice (`entries.tsv` carries no path), so there was nothing to contradict. `candidates.md`'s pointers were verified against the source and all nine matched the code.

**QUESTIONS**: none.

**CALLEES**: none added or changed; the entries use line-range regions, so no call became an item.

Files in the slice folder: `counts.md`, `merged.tsv`, `review-pci_bus.txt`, `times.tsv`.