SLICE: dx-g7-mpu401-01 (lane dx-g7-mpu401, dictionary mpu401)

FIXED: 5

- `mpu401:register:0xC9D2` row 1 (wrong) - reader right. A PC-98 base of 0xC9D0 is kept by mpu401.cpp:691 and the else branch installs `MPU401_WriteCommand`/`MPU401_ReadStatus` at base+2 (719, 721), so a handler does sit at 0xC9D2. The negation is gone; the entry now states what reaches the port.
- `mpu401:register:0xC9D2` row 2 (wrong) - reader right. 719 installs the command write handler at base+2 for any PC-98 base in 0xC000-0xF8D0, so a write at 0xC9D2 is handled when the base is 0xC9D0. The sentence was removed and replaced by a write row saying exactly that.
- `mpu401:register:0xC9D2` row 3 (over) - reader right. "the only base+0x100 write install" rested on two lines. The row is gone; the new row 1 quotes the whole SB16 `if` body 701-709, where both command installs (707, 709) are base+0x100 under the 0x80D2-0x80DE guard.
- `mpu401:register:0x2A20..0x2A2F` row 1 (over) - "as the only handler" dropped; the row now reads "as write handler, on the build that is not PC-98" and quotes 724-726 (the empty PC-98 `if` and its `else`) with 746-752 and 753-761.
- `mpu401:register:0x2A20..0x2A2F` row 2 (over) - quotes widened to 746-752 and 753-761, which hold all sixteen installs 0x2A20-0x2A2F, plus 724-726 for the non-PC-98 branch.

KEPT: 0

CHECK: mpu401 exit 0 (`rows check --partial`, TOTAL entries 7, items 111, open 0, faults 0)

ALSO CHANGED, rows no reader refuted:

- `mpu401:register:0xC8D2` rows 2 and 3: the same slip the reader found in C9D2 - a port named as one handler when the base decides. With base 0xC8D0, 0xC8D2 is the command/status port, not data. Both sentences now begin "With the base at 0xC8D2".
- `mpu401:register:0xC8D2` row 1: added quotes 720 and 721 so "the data handlers" and "the command handlers" are both backed by lines (only 718 and 719 were quoted).
- `mpu401:register:0xE0D2` row 1: "The PC-98 command and status port is base+2" was true only off the SB16 branch (base 0x80D2-0x80DE installs at base+0x100, 707). Narrowed to "With the default PC-98 base 0xE0D0".
- `mpu401:register:0xC9D2` name: "C9D2, no MPU-401 port" was false; now "PC-98 port at C9D2".
- Digests: `rows quote --stamp` wrote the 25 new/changed quotes; 50 kept theirs.

QUESTIONS: none. Review of the slice regenerated at `dx-g7-mpu401-01/review-mpu401.txt`; `corrections.tsv` is in the corrector folder.