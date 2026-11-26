SLICE dx-g7-mpu401-01

Rows read: 17. Closures read: 0.

Verdicts: ok 12, over 3, wrong 2, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0.

Lines that are not `ok` (reader.tsv:12-16):

- `mpu401:register:0xC9D2` row 1 (`is`, extra): wrong. "No handler is installed at 0xC9D2" is contradicted by the code around it: line 719 installs `MPU401_WriteCommand` at `baseio+(IS_PC98_ARCH?2u:1u)`, and line 691 accepts any PC-98 base in 0xC000-0xF8D0, so `mpubase=0xC9D0` puts a command handler at 0xC9D2 (and `mpubase=0xC9D2` a data handler there).
- `mpu401:register:0xC9D2` row 2 (`write`, extra): wrong. Same cause: "A write at 0xC9D2 reaches no handler" is false when the base is 0xC9D0, where line 719 handles it.
- `mpu401:register:0xC9D2` row 3 (`write`, extra): over. "The only base+0x100 write install" is a claim of exclusivity no quoted line shows; read around, it is true (line 707 is the file's sole `+0x100` install) (true around: dosbox-x:src/hardware/mpu401.cpp:706-721).
- `mpu401:register:0x2A20..0x2A2F` row 1 (`is`, extra): over. "as the only handler" is a negation no quoted line shows, and the installs sit inside the non-PC-98 `else` (lines 724-726); both are true around (true around: dosbox-x:src/hardware/mpu401.cpp:724-762).
- `mpu401:register:0x2A20..0x2A2F` row 2 (`place`, place): over. The quotes name only 0x2A20 and 0x2A2F; the fourteen ports between are installed at lines 747-760 (true around: dosbox-x:src/hardware/mpu401.cpp:747-760).