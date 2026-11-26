SLICE dx-g10-pci_bus-02 (dictionary `pci_bus`, entries `0x4D..0x4F`, `0x54..0x57`, `0xC0`, `0xE0`)

FIXED 0

KEPT 0

CHECK pci_bus rc=0 (`TOTAL entries 20, items 383, open 0, faults 0`)

ALSO CHANGED none. The reader returned 17 lines, all `ok`, so there was nothing to correct. I still re-read the four entries against the sources at the pins (`rows quote` confirms every digest; `dosbox-x-presence` `src/hardware/pci_bus.cpp` 245-246, 300-305, 318-322, 324-342, 347 and `include/pci_bus.h` 77-78; `rbil61:INTERRUP.E` 2571): the 11 `agrees` closures, the five `extra` notes and the confirmed absence of negations all hold, and `C0h`/`E0h` do fall to the `default` arm of `config_read` before `return config[regnum]`. The dictionary and the callee table are untouched. `review-pci_bus.txt` was regenerated with `rows review`; its bytes are identical to the file the writer left.

QUESTIONS none.