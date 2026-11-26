SLICE core-sound-03 (lane core-sound; dictionaries sn76496-device, sn76496, saa1099-device, saa1099)

FIXED 11

- sn76496-device note 101 (mame, row 7): added quotes mame 152-163 (signature naming the `sega` parameter), 180-181 (`sn76496_device` passes false) and 231 (`device_start`), so "at device start", "register 0x00 selected" and the 0x400/max volumes rest on the quoted lines.
- sn76496-device note 102 (dosbox-x, row 7): added quotes 146-157 (signature naming `sega`) and 230 (`device_start`); the sentence's "constructed with the Sega flag set" now rests on 146-157 with 176.
- sn76496 0x04 notes 3 and 4: class `extra` -> `differs` on row 2 (line 221 of the datasheet is an official subject). Each note now quotes the case 4 body plus the noise-period lines, and its sentence carries the agreeing half; the now-redundant `agrees` (mame 353-358, dosbox-x 337-340) left the `closed` list, since a note and an `agrees` of one emulator on one row are two classes.
- sn76496 0x06 row 5: sentence trimmed to "The shift rates are N/64, N/128, N/256 and the tone generator 3 output."; the definition of N is line 180, inside entry 0x00's region, so it cannot be quoted here.
- saa1099-device notes 101 and 102 (mame, dosbox-x, row 6): `differs` showed no difference, so both notes were removed and row 6 now closes with `agrees` mame 150 (`m_all_ch_enable(false)`) and dosbox-x 154 (`m_all_ch_enable(0)`). Lines 150 and 154 are declared as one-line regions so the stores are citable items.
- saa1099 0x00..0x05 row 6: quote widened from 378-381 to 378-384 (map rows of registers 00 to 05).
- saa1099 0x08..0x0D row 5: quote widened from 387 to 387-392 (map rows of registers 08 to 0D).
- saa1099 0x18..0x19 row 1: sentence trimmed to "Registers 18 and 19 are envelope generators 0 and 1."; no line groups channels.
- saa1099 0x18..0x19 row 8: sentence now names the bits per register, "E07 to E00 in register 18, E17 to E10 in register 19, bit 6 unused", as lines 404-405 show.

KEPT 0 (no reader verdict was overruled).

CHECK (rows check --partial, exit code per dictionary):
- sn76496 rc=0 (TOTAL entries 8, items 234, open 0, faults 0)
- sn76496-device rc=0 (TOTAL entries 1, items 153, open 0, faults 0)
- saa1099 rc=0 (TOTAL entries 8, items 284, open 0, faults 0)
- saa1099-device rc=0 (TOTAL entries 1, items 224, open 0, faults 0)

ALSO CHANGED: none. No row the reader passed was touched; the second pass over the other `agrees`, notes and negations ("unused" on registers 0x18..0x19/8 and 0x1C/1) found no further sentence its lines do not carry. Within the refuted rows only, the two mame/dosbox-x `agrees` on sn76496 0x04 row 2 were folded into the `differs` sentences, and the two one-line regions were added to saa1099-device to make the constructor stores citable.

Files left in the corrector folder: `corrections.tsv` (11 lines plus header, all `fixed`). `review-<dictionary>.txt` regenerated for all four dictionaries in the slice folder.

QUESTIONS: `rows check` refuses an `agrees` on a constructor member-initialiser, and `rows check` cannot take a constructor as a `function` region (`INVALID: no definition of saa1099_device::saa1099_device`), so the only way to close a documented reset row on the code that does it is to declare a one-line `lines` region for the initialiser itself. If that is the intended mechanism it may be worth saying so in the rows doc; if not, a `store` class for member initialisers would avoid the region.