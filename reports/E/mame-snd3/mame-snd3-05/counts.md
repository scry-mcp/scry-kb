# mame-snd3-05 counts

Entries written: 22 of 22 (dictionary ym2610). Not written: none.
- 18 official: 0x70..0x7F, 0x80..0x8F, 0x90..0x9F, 0xA0..0xA3, 0xA4..0xA7, 0xA8..0xAB, 0xAC..0xAF, 0xB0..0xB3, 0xB4..0xB7, 0x100, 0x101, 0x102, 0x108..0x10D, 0x110..0x115, 0x118..0x11D, 0x120..0x125, 0x128..0x12D, 0x130..0x13F.
- 4 `source: emulator` with `searched`: 0xFF (the manual has no ID code), 0x140..0x14F, 0x150..0x15F, 0x160..0x16F (second-bank FM; see the question in the report).

Rows by party: doc 62 (write 35, is 27), mame 26 (extra 17, differs 8, place 1). dosbox-x: none (the dictionary declares mame only).
Verdicts on the 35 doc rows that owe one (subject not `is`): agrees 27, differs 8, absent 0, unfollowed 0.

Callees added: none. callees.json is unchanged.

Documents: the YM2610 capture already in the table. Found or added: none. NEEDS-OCR: none. Missing: none.

Header change: ym2610 `official` widened by 604, 614-617, 754-756, 757-759, 760-762, 763-765, 766-768, 769-771, 772-774, 775-777, 778-780, 798-802, 803-805, 806-808, 809-812, 813-816, 817-820, 821-824, 825-828, 849-861, 863-873, 876-879, 882-895, 897-911, 913-926, 928 and 1211-1239.
Left out of the declared ranges on purpose (no entry of mine owns them): 600-603 and 605-613 (the rest of the allocation map), 829-845 (status read table), 931-1000 (ADPCM-A synthesis process and sound source tables), 1263-1297 (status read description).

Auditor findings: 14 reported. Fixed: wrong line cited for the ADPCM-A shift (0x110 row 4: 1853, not 1850); 0x120 and 0x128 notes now quote the shift, the stop and the comparison lines; "two bits" dropped from 0xA4 row 1 and 0x101 row 2; rows with a "drawn as --" or "drawn filled" part split into a write row and an `is` row (0x100, 0x101, 0xB4..0xB7); the OPNA engine line (ymfm_opn.h 650) added to the 0xB4..0xB7 verdicts and to the second-bank notes; the channel-mask init line added to the 0x130..0x13F note; the 0xFF `searched` sentence no longer claims "the only mention". Left as they are: the write-route `agrees` of the ADPCM-A "$xx is ..." label rows (the same form slice 04 uses for ADPCM-B), and the cut display of long accessor lines in `rows review` (the lines themselves hold 0x18 and 0x28).
Check after the fixes: rows check --partial and rows check both exit 0 on ym2610 (50 entries, 1055 items).
