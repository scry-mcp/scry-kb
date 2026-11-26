SLICE dx-g10-ps1-01 (dictionary ps1_sound, 6 entries: 0x200, 0x202, 0x203, 0x204, 0x205, 0x206).

Rows read: 49 (doc rows and emulator notes).
Closures read: 22 (3 `agrees`, 1 `unfollowed`, 18 `closed` with a reason).
Verdicts: ok 69, vs 2. No `over`, `wrong`, `party`, `agrees-no`, `unfollowed-no` or `unreadable`.

Every quote was checked against the files themselves: all dosbox-x lines match `src/hardware/ps1_sound.cpp` and all datasheet lines match `IBM-PS1-Technical-Reference-57F1970.raw.txt`. Files written: `reader.tsv` (71 lines, in print order) and `times.tsv`.

Lines that are not ok:

- ps1_sound	ps1:register:0x202	row S10	vs	Class should be `absent` naming row 10: the whole 0x202 write case (171-181) ignores bit 6 and nothing observable replaces the manual/auto selection; the identical body is classed `absent` for bits 2 and 5 (rows S5, S8), so `differs` here shows no difference.
- ps1_sound	ps1:register:0x202	row SX	vs	It is not `extra`: datasheet 14655-14657 ("A read of the data from port 200 resets this bit") and the 0x200 entry's row 1 both speak of a 0x200 read clearing bit 4 (0x10), so the second half of the sentence has an official subject; it is a `differs` naming row 2 (and row S1 already states that clear).