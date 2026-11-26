SLICE

dx-g10-ide-01, lane dx-g10-ide, dictionary `ide` (13 listed keys, all written), emulator DOSBox-X.

WRITTEN

13 entries, in `pkg/knowledge_rows/ide.json`:
ide:register:0x1F0, 0x1F1, 0x1F2, 0x1F3, 0x1F4, 0x1F5, 0x1F6, 0x1F7, 0x3F6, 0x3F7 (official, ATA-1), 0x430, 0x432, 0x435 (source: emulator, with `searched`).

Rows: 73 `doc` and 30 `dosbox-x` notes (28 `extra`, 2 `differs`). Verdicts on the official entries: 16 `agrees`, 3 `unfollowed`, 2 `differs`, 0 `absent`. 113 quotes, all stamped. Files in the slice folder: `review-ide.txt`, `counts.md`, `times.tsv`.

NOT WRITTEN

None. No key was merged into a range; the thirteen listed keys each have their own entry, so no `merged.tsv` was needed.

CHECK

- `rows check pkg/knowledge_rows/ide.json` -> exit 0 (TOTAL entries 13, items 603, open 0, faults 0).
- `rows check --partial` on the same file -> exit 0.
- Official coverage: 244 declared official lines, 241 owned by an entry, 3 closed in the dictionary, 0 owned by none.

DOCUMENTS

- Found and added: `ATA-ATAPI-1.raw.txt` in `pkg/knowledge_index/datasheets.json` — "AT Attachment Interface for Disk Drives, X3T10/791D revision 4c", the draft proposed standard later published as ANSI X3.221-1994, from the Internet Archive ATA/ATAPI collection (url resolves 200; the second URL is the holding collection's page, since no separate mirror was found and the Wayback Machine answered 403 for every request today). PDF digest 29f47b7b…, capture digest 4e4cfb61…, `pdftotext -raw` 26.10.0, text `layer`. PDF and capture are in `~/.local/state/scry/documents/`.
- Downloaded and dropped (deleted, no table row): ATA/ATAPI-7 Volume 1 rev 4b and ATA/ATAPI-4 rev 18. ATA-7 V1 has no Drive Address register, so ATA-1 covers all ten AT ports alone.
- Missing: a document for the PC-98 ports 0x430, 0x432, 0x435. MAME 0.289 has no IDE use of those addresses (grep over `src/`); bitsavers' `nec/` holds peripherals only; the 1986 PC-9800 technical data book scan predates IDE; no free NEC data book or index entry was found. Those three entries are `source: emulator`.
- NEEDS-OCR: none.

OLD ENTRY WRONG

`entries.tsv` names the old entries but carries no old-dictionary path, so these are the listed names against the lines:

- 0x1F1 "Feature register read (HOB)": HOB is not in ATA-1 (it is the ATA-7/LBA48 high-order-byte bit of the Device Control register); the port is the Error register on read and Features on write.
- 0x3F6 "(IRQ enable, HOB, host reset bit 2)": bit 2 is SRST in ATA-1, not "host reset"; HOB does not exist there.
- 0x1F7 "Status read (clears pending IRQ)": true of the document, but DOSBox-X clears the pending interrupt only when the drive is not busy, so the parenthetical is not true of the emulator (recorded as a `differs` note).
- The candidate file's function names do not exist (`ide_base_read_0`, `ide_alt_read_0`, `ide_pc98_sel_read_430`). The real handlers are `ide_baseio_r/w`, `ide_altio_r/w`, `ide_pc98ctlio_r/w`; every line was re-read from the source.

QUESTIONS

1. Document class: the fixed set is `maker-datasheet`, `maker-guide`, `second-source`, and none describes a standard published by the manufacturers' committee. I filed ATA-1 as `maker-guide`. A fourth class (or a ruling that a standards body's document is `maker-guide`) would remove the guess.
2. The `state` items: a register that hands out a device member (`dev->feature`, `dev->count`, `dev->lba`, `dev->status`) makes the lister owe one item per function in the whole file that writes that member — 164 `unseen` closures in this one dictionary, all with the same reason. The rule is right about who owns the fact, but a per-member report instead of a per-member-per-function one would cut that tail without losing evidence.
3. The check accepted an `agrees` on 0x1F0 read whose only effect was `ret = dev->data_read(iolen)` with `data_read` decided `engine`. The audit flagged it and I changed it to `unfollowed`. Question: should a store of an engine callee's result count as an effect for `agrees`? I judged it should not, but the script does not distinguish it.

CALLEES

16 decisions added to `pkg/knowledge_rows/callees.json`, none changed:
engine: `data_read`, `data_write`, `writecommand`, `deselect`, `select`;
writes: `execute_device_diagnostic`, `raise_irq`, `lower_irq`, `check_device_irq`, `PC98_IDE_UpdateIRQ`, `PIC_ActivateIRQ`, `PIC_DeActivateIRQ`, `host_reset_begin`, `host_reset_complete`, `IDE_PC98_Select`;
none:accessor: `match_ide_controller`.