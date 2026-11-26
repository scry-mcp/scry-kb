# mame-snd3-04 counts

Entries written: 22 of 22. Not written: none.
- ym2610 (22): 0x0D, 0x0E..0x0F, 0x10, 0x11, 0x12..0x13, 0x14..0x15, 0x16..0x17, 0x18, 0x19..0x1A, 0x1B, 0x1C, 0x21, 0x22, 0x24, 0x25, 0x26, 0x27, 0x28, 0x30..0x3F, 0x40..0x4F, 0x50..0x5F, 0x60..0x6F.
- 21 are official; 0x0E..0x0F is `source: emulator` (the manual's SSG table ends at $0D), with `searched` filled.

Rows by party (my entries): doc 70 (write 47, is 23), mame 12 (differs 7, extra 4, place 1). dosbox-x: none (the dictionary declares mame only).

Verdicts on the 47 doc rows that owe one: agrees 41, differs 6, absent 0, unfollowed 0.
Notes of mame by class: differs 7 (two on one row of 0x18), extra 4, place 1, absent 0.

Callees added: none; callees.json is byte-identical to its state at the start.

Documents: the YM2610 capture already in the table (added by the previous slice). Found: none new. Added: none. NEEDS-OCR: none. Missing: none.

Header change: ym2610 `official` widened from 620-662 to cover 663-665, 668-710, 713-719, 720-722, 723-725, 726-728, 729-731, 732-735, 736-738, 742-744, 745-747, 748-753, 1009-1124, 1189-1209 and 1243-1254. Check reports 241 official lines, all owned by an entry.

Left out of the declared official ranges on purpose (no entry of mine owns them, the next slice may widen):
- 740-741, the $29 to $2F cells drawn as = signs between the key-on and detune rows.
- 552-591, the ADPCM register initial values table (its lines mix the ADPCM-A and ADPCM-B columns).
- 1126-1178, the ADPCM-B synthesis procedure table, and 1263-1297, the Status 0 and Status 1 read description.

Auditor findings: 8 reported (type A: 8, type B: 0, type C: 0). All 8 stood on reading and were fixed by quoting more lines or narrowing the sentence: 0x10 row 5 (the REPEAT proviso of the Japanese line added), 0x28 row 2 ("one-bit" dropped), 0x0D note (the SSG override guard quoted and named), 0x0E..0x0F `searched` (the allocation map line 607 named), 0x14..0x15 note and row 5 (shift lines quoted, "low eight bits" dropped), 0x19..0x1A note (the clock call and the nibble condition quoted), 0x27 note (the mode-write handler lines quoted).
Check after the fixes: rows check --partial and rows check both exit 0 on ym2610 (28 entries, 561 items).
