SLICE dx-d3-01 (dictionary `bda`, 30 entries)

FIXED 5

- `ibm-pc:memory:0040:0000`, agrees dosbox-x 2 (agrees-no): the closure cited 12685-12687, and 12687 stores 10 to `BIOS_COM1_TIMEOUT` (0x47C), which row 2 does not say. Narrowed the `agrees` to 12685-12686 and added extra note 5, quoting 12687 with `bios.h` 108.
- `ibm-pc:memory:0040:0002`, agrees dosbox-x 2 (agrees-no): same slip at 12691 (`BIOS_COM2_TIMEOUT`, 0x47D). `agrees` narrowed to 12689-12690; extra note 5 quotes 12691 with `bios.h` 109.
- `ibm-pc:memory:0040:0008`, agrees dosbox-x 2 (agrees-no): same slip at 12708 (`BIOS_LPT1_TIMEOUT`, 0x478). `agrees` narrowed to 12706-12707; extra note 7 quotes 12708 with `bios.h` 102.
- `ibm-pc:memory:0040:000E`, row 4 (vs): `differs` changed to `absent`, quoted over the whole `BIOS_SetLPTPort` body (12704-12719), where a fourth store would be and nothing happens. An `absent` note claims none of its lines, so its other cases are now closed `parent` to their owning entries (see ALSO CHANGED).
- `ibm-pc:memory:0040:0040`, row 3 (over): the sentence named the decrement each tick and the motor-off call, neither inside 6428-6431. Quotes now 6319 (the `INT8_Handler` the tick reaches) and 6427-6435 (read, decrement, wrap, motor-off), and the sentence was trimmed to those.

KEPT 0

CHECK
- bda: `rows check --partial` rc=0 (30 entries, 364 items, open 0, faults 0)

ALSO CHANGED (rows no reader refuted, and why)
- `0040:000A` row 4 and `0040:000C` row 4, both extra notes added: DOSBox-X stores 10 in the parallel port 2 and 3 timeout bytes (0x479 at `bios.cpp` 12712 / `bios.h` 103, 0x47A at 12716 / `bios.h` 104). The same slip the reader found in the timeouts of ports 1, and the lines the `0040:000E` parent closures must name have to be held by those entries.
- `0040:000E` closures: three `parent` closures, 12706-12709 to `0040:0008`, 12710-12713 to `0040:000A`, 12714-12717 to `0040:000C`, the case blocks of the first three ports. They keep every item of the function covered after the note became `absent`, which claims nothing.

QUESTIONS
- None.