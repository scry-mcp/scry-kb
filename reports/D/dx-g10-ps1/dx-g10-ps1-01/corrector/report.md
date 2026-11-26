SLICE: dx-g10-ps1-01, dictionary `ps1_sound`, 6 entries (0x200, 0x202, 0x203, 0x204, 0x205, 0x206).

FIXED: 2 (both reader verdicts stand)

- `ps1:register:0x202` row S10 (dosbox-x, `on: bit 6`): `differs` → `absent`, row 10. Verified: lines 171-181 are the whole `case 0x0202:` of `PS1SOUNDWrite`; the only test is `if( data & 3 )` at 174, and bit 6 (0x40) is never read, so nothing observable replaces the manual/auto joystick selection. Rows S5 (bit 2) and S8 (bit 5) already carry `absent` over this same body, so the reader's consistency argument holds.
- `ps1:register:0x202` row SX (dosbox-x, `on: is`): `extra` → `differs`, row 2. Verified: datasheet 14655-14657 ("A read of the data from port 200 resets this bit") is quoted by this entry's doc row 2 and by the 0x200 entry's doc row 1, so the note's second half has an official subject and `extra` fails its test. The sentence is unchanged: the rebuilt status is the departure, and the 0x200-read clear at line 238 stays in it.

KEPT: 0.

CHECK: `ps1_sound` exit 0 (`rows check --partial`), run after the edits; all six entries report `open 0, faults 0`, 89 official lines owned.

ALSO CHANGED: none. Swept every remaining `agrees` (0x200 row 2 at 159-167; 0x202 rows 4 and 3 at 94-97 and 101-105), the one `unfollowed` (0x205 row 1 at 214-219, with `FillUp` and `write` both `engine` in `callees.json`), and every negation (0x200 S1; 0x202 S5, S7, S8, S9, S11; 0x203 S2r; 0x204 S1). Each already cites the whole body that shows it, and no other note misclassed its subject, so nothing else was touched. The callee table needed no change.

Files: `corrector/corrections.tsv` written; `review-ps1_sound.txt` regenerated in the slice folder (the extra-note appendix is gone, S10 now prints as `absent`, SX as `differs row 2`).

QUESTIONS: none.