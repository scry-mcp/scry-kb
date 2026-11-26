SLICE
dx-g10-pci_bus-01, lane dx-g10-pci_bus, dictionary pci_bus. Edited `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-g10-pci_bus/pkg/knowledge_rows/pci_bus.json`; wrote `corrector/corrections.tsv` and regenerated `review-pci_bus.txt` in the slice folder.

FIXED: 6
- `0xCF8` row 102 (over): added the quote of `write_pci_addr` at `src/hardware/pci_bus.cpp:54-58`; with 84-85 the read returns the value stored at 58.
- `0x00..0x01` row 101 (over): dropped "which the list does not give". The vendor table (70-1192) holds no `D05Bh`, but an absence has no line to quote.
- `0x0E` row 101 (over): added the quote `src/hardware/ide.cpp:6178`; the PIIX IDE card is the fourth `PCI_Device` subclass and also stores 00h at 0Eh.
- `0x10..0x13` row 102 (over): replaced the four mask lines with the switch at 218-225 and 226-236 plus 269, and the sentence now names the cards the case labels give; the enum dates are no longer claimed.
- `0x3C` row 101 (wrong): `extra` changed to `differs` naming row 1, and the three cards that store FFh replace "every emulated card"; the PIIX IDE writes no 3Ch, so it stays 00h from the memset at `pci_bus.cpp:119`, and FFh lies outside row 1's 00h-0Fh encoding.
- `0x41..0x43` row 101 (sweep): widened the quote 274-276 to 272-276 so the "Voodoo2" condition is inside it.

KEPT: 0. All five refuted lines were right; I read each row, its lines and the code around them.

CHECK
- pci_bus: `rows check --partial` exit 0 (16 entries, 339 items, 0 open, 0 faults).

ALSO CHANGED
- `0x41..0x43` row 101, which the reader passed: its "Voodoo2" attribution rested on line 272, outside the quoted 274-276. That is the same slip the reader found at `0xCF8` row 102 (a claim whose basis lies outside the quote), so the quote now runs 272-276. No other agrees, unfollowed or negation carried that slip; the remaining notes were read once more and left.

QUESTIONS: none.