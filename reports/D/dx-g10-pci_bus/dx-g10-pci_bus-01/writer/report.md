SLICE
dx-g10-pci_bus-01 of lane dx-g10-pci_bus, dictionary `pci_bus`, emulator dosbox-x. Dictionary written at `.../dx-g10-pci_bus/pkg/knowledge_rows/pci_bus.json`; slice records in `.../dx-g10-pci_bus-01/` (`review-pci_bus.txt`, `counts.md`, `times.tsv`).

WRITTEN
16 entries covering all 28 listed keys, no `merged.tsv` needed (every listed key falls inside its covering entry's range): `0xCF8`, `0xCFC..0xCFF`, `0x00..0x01`, `0x02..0x03`, `0x04..0x05`, `0x06..0x07`, `0x08`, `0x09..0x0B`, `0x0C`, `0x0D`, `0x0E`, `0x10..0x13`, `0x3C`, `0x40`, `0x41..0x43`, `0x4C`. 67 rows (45 doc, 22 dosbox-x), 42 `agrees`, 3 `see-also`.

NOT WRITTEN
None.

CHECK
`pci_bus.json`: `rows check --partial` exit code 0 ("TOTAL entries 16, items 339, open 0, faults 0"). `slice_complete.py`: "all entries written", exit 0. `rows review` exit 0, saved as `review-pci_bus.txt`.

DOCUMENTS
None found and none added. The official source is Ralf Brown's list already in the tool: `rbil61:PORTS.C` 364-381 (mechanism 1), `rbil61:INTERRUP.E` 2527-2571 (table 00878 of configuration data, with 00879/00880/00882) and 69-70/567/1192 (table 00732 of vendor IDs). No datasheet capture, no NEEDS-OCR. The pre-pass `candidates.md` was treated as a pointer only; every line was re-read at the pin and no candidate line disagreed with the source.

OLD ENTRY WRONG
No old dictionary was supplied (the fifth column of `entries.tsv` is empty), so there is no old entry to contradict.

QUESTIONS
None: no check rule blocked a row. One interpretation is recorded rather than questioned: the documented bit meanings of the command and status words are `is` rows, and the emulator's side (write masks, reset values, no gating on the enables) is carried by `extra` notes over the store bodies, since DOSBox-X stores those words and acts on none of their bits.

CALLEES
No decisions added or changed. All coverage regions are sections of lines and every closure lies inside a declared region, so no callee decision was owed.