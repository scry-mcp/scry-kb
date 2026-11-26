# mame-snd2-02 counts

Entries: 22 written, 0 not written (4 in ymopn-device, 18 in ym2203).

Rows by party: doc 83, mame 49.
MAME notes by `vs`: place 24, extra 16, differs 5, absent 4.
Verdicts on doc rows: agrees on 37 rows, differs 5, absent 4, unfollowed 0.
Closures by reason: agrees 110, structure 95, key 8, elsewhere 4, layout 3, dead 1.

Callees added or changed: none (callees.json untouched).

Documents:
- found and added to the document table: YM2203 data sheet (Yamaha, 1989-11, bitsavers, OCR layer, maker-datasheet), capture YM2203.raw.txt.
- the YM2608 manual (YM2608.raw.txt) was already captured under ~/.local/state/scry/documents/ by another lane; its row was copied unchanged into this lane's table.
- missing: YM2610 and YM2612 have no accepted document. ymopn-device entries ym2610 and ym2612 are `source: emulator` with `searched` filled. A Japanese YM3438 data sheet (the CMOS OPN2) exists at archive.org item yamaha-chip-jpn; not used (other part number, garbled Japanese OCR).
- NEEDS-OCR: none.

Official ranges declared (YM2203.raw.txt): the register dictionary ym2203 declares 185-228 and 246-394; entries 0x40 and up are another slice's, so 69 of its lines are still owed under --partial.
