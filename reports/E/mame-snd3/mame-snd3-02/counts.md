# mame-snd3-02 counts

Entries written: 22 of 22 (dictionary ym2608). Entries not written: none.
The two entries for key 0x108 are written with `access` read and write, so their ids are ym2608:register:0x108:read and ym2608:register:0x108:write.

Rows by party: doc 114, mame 16 (dosbox-x: none, the dictionary declares mame only).

Verdicts on the doc rows (one class per row):
- agrees: 42
- differs: 12
- absent: 0
- is (description or advice, no verdict owed): 60
- extra notes: 4 (not verdicts)

Callees added: none. callees.json is byte-identical to its state at the start.

Documents: the YM2608 capture slice 01 added is the only one used. Found or added by this slice: none. NEEDS-OCR: none. Missing: none.
Header change: the dictionary's `official` ranges were widened to the lines these entries own (536-552, 553-562, 563-607, 653-749, 750-880, 892-904, 907-918, 931-935, 1240-1341, plus 170-172); lines left out on purpose: 608-646 (qualitative algorithm prose), 919-930 (software LFO advice), 905-906 (the LFO speed table, subject of register 0x22), 540 is closed see-also inside entry 0x30..0x3F.

Auditor findings: 5 reported, all fixed by widening quoted lines or narrowing the sentence; 4 further doubts the auditor did not report were read and left (0x30..0x3F row 8, 0x102..0x103 row 5, 0xB4..0xB7 row 8, the two log-message notes).
Check: rows check --partial and rows check without --partial both exit 0 on the whole dictionary (44 entries).
