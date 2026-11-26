# mame-snd3-03 counts

Entries written: 22 of 22. Not written: none.
- ym2608 (16): 0x109..0x10A, 0x10B, 0x10C..0x10D, 0x10E..0x10F, 0x110 (official), and the eleven second-bank FM ranges 0x130..0x13F, 0x140..0x14F, 0x150..0x15F, 0x160..0x16F, 0x170..0x17F, 0x180..0x18F, 0x190..0x19F, 0x1A0..0x1A3, 0x1A4..0x1A7, 0x1B0..0x1B3, 0x1B4..0x1B7 (`source: emulator`, see below).
- ym2610 (6, new dictionary file): 0x00..0x05, 0x06, 0x07, 0x08..0x0A, 0x0B, 0x0C.

Rows by party (my entries): ym2608 doc 29, mame 39; ym2610 doc 16, mame 2. dosbox-x: none (the dictionaries declare mame only).

Verdicts on doc rows (one class per row), my entries:
- ym2608: agrees 15, differs 3, absent 1, is 10.
- ym2610: agrees 9, is 7.
Notes of mame by class: ym2608 extra 24, place 11, differs 3, absent 1; ym2610 extra 2.

Callees added: none; callees.json is byte-identical to its state at the start.

Documents:
- ym2608: the YM2608 capture already in the table.
- ym2610: added YM2610.raw.txt, the Yamaha YM2610 Application Manual v1.12 (1995-01-20) as an HTML transcription with part of the Japanese translated (ajworld.net), class maker-guide, text layer. Files in ~/.local/state/scry/documents: YM2610.html (the page, digest in the table's `pdf` field because the page is not a PDF) and YM2610.raw.txt (made by ocr-recipes/html-text.py). The Wayback copy named as `archive` is byte-identical to the page. Furrtek's 9-page PDF (a fan translation) was not used. Missing: none. NEEDS-OCR: none.

Header changes: ym2608 `official` range 1240-1341 widened to 1240-1395 (the manual's ADPCM-B registers $09 to $10). ym2610 header written with `official` 620-662 (the SSG register table up to $0C); the next slice widens it for $0D onwards.

Auditor findings: 13 reported. Fixed by widening or adding quoted lines, or by narrowing the sentence: 1, 2, 4, 5, 7, 8, 9, 11, 12, 13. Left: 3 (the review prints line 137 of ymfm_ssg.h cut off; the source line shows the $01 high nibble), 6 (the whole body where a DAC conversion would be, the channel write handler, is 78 lines, over the 12 lines an `absent` may cite), 10 (the store at line 1012 is in reset(); a function header is not citable without its calls).
Check: `rows check --partial` and `rows check` (without --partial) both exit 0 on ym2608 (60 entries) and ym2610 (6 entries).
