# vga_ati slice dx-g10-vga_ati-01

Entries written: 3
- vga_ati:register:0x1CE (extended index)
- vga_ati:register:0x1CF (extended data)
- vga_ati:register:0xBB (input status)

Entries not written: none of the listed three; the dictionary covers no other index.

Rows by party: doc 0, dosbox-x 13, mame 0.

Verdicts by class: agrees 0, unfollowed 0, differs 0, absent 0; notes extra 11, place 2.
The dictionary is source: emulator, so no doc row exists and no emulator gives a verdict.

Items listed by the coverage lister: 28, all closed (open 0).

Callees added, both `engine`: dosbox-x:IO_RegisterWriteHandler, dosbox-x:IO_RegisterReadHandler.

Documents found: none. The ATI 18800 (and the 28800 of MAME's ati_vga) has no maker datasheet at the
five places searched; the dictionary is source: emulator with `searched` filled.
NEEDS-OCR: none (no document capture was met).

Quotes: 22, each stamped with its digest.

Audit: one read-only pass over `rows review`. Two findings stood and were fixed: the 0x1CF `is`
row claimed the byte belongs to the index-named register while the code discards every index but
0xBB, and the port-number rows cited handler bodies that never name the port. Each row now quotes
the installer line that binds its handler to its port. The third finding is the review's
rendering cutting line 88 at 100 columns; the stored quote holds the whole line and its digest,
and `check` verifies it at the pin.

Closures beyond rows: one `parent` in 0x1CF (line 100, the input status byte written by
SVGA_Setup_ATI, owned by 0xBB) and two `structure` in 0xBB (the two dispatch lines 68 and 80).
