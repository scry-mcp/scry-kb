SLICE dx-g10-pci_bus-01

Rows read: 67
Closures read: 22
Verdicts: `ok` 84, `over` 4, `wrong` 1

Not `ok`:

- pci_bus `ibm-pc:register:0xCF8` row 102 `over`: 84-85 return pci_caddress; "the last value written" is the store at pci_bus.cpp:58, outside the quote (true around: dosbox-x:src/hardware/pci_bus.cpp:54-58)
- pci_bus `ibm-pc:register:0x00..0x01` row 101 `over`: 130/161/244 give D05Bh/5333h/121Ah and 121 stores it; "which the list does not give" is an absence the quotes do not show (the vendor table is 70-1192)
- pci_bus `ibm-pc:register:0x0E` row 101 `over`: 143/206/257 store 00h, but a fourth PCI card, the PIIX IDE, also stores 00h at ide.cpp:6178, outside the quotes (true around: dosbox-x:src/hardware/ide.cpp:6178)
- pci_bus `ibm-pc:register:0x10..0x13` row 102 `over`: 224/231/234/269 give the masks; which cards each group holds is the case labels 218-236 and "newer" the enum dates, outside the quotes (true around: dosbox-x:src/hardware/pci_bus.cpp:218-236, include/dosbox.h:184-194)
- pci_bus `ibm-pc:register:0x3C` row 101 `wrong`: 145/208/265 store FFh, but the PIIX IDE card never writes 0x3C, so it stays 00h from memset(config,0,256) at pci_bus.cpp:119; FFh is also outside the 00h-0Fh encoding of row 1, so extra should be differs