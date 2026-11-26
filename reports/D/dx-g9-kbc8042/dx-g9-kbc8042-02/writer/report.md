SLICE
dx-g9-kbc8042-02, lane dx-g9-kbc8042: the keyboard's Reset (0xFF) and the PS/2-mouse commands (0xE6..0xEC) of the `kbc8042` dictionary. The dictionary now holds all 36 entries of the lane.

WRITTEN
8 entries: `kbc8042:register:0xFF`, `0xEC`, `0xEB`, `0xEA`, `0xE9`, `0xE8`, `0xE7`, `0xE6`.
20 rows: 3 of the document, 17 of dosbox-x (15 `extra`, 2 `differs`, 0 `absent`, 0 `place`); 27 `structure` closures. 0xFF is one entry: the keyboard Reset has three doc rows from the maker's guide (capture 16093-16103), and a 0xFF delivered to the auxiliary device is an `extra` note in it, since a key is written once. The seven auxiliary entries are `source: emulator` with the five `searched` places recorded.

NOT WRITTEN
None.

CHECK
`kbc8042` `rows check --partial` rc=0: `TOTAL entries 36, items 910, open 0, faults 0` (the 28 entries of slice 01 still close). `rows review` of the whole dictionary is in `review-kbc8042.txt`.

DOCUMENTS
- Used: IBM PS/2 Hardware Interface Technical Reference, May 1988, already in the lane's table as `PS2-HITR.raw.txt`. Added to the dictionary header's `official`: `16093-16103`; `covers` amended to say the auxiliary-device commands have no document.
- Not found: IBM Personal System/2 Mouse Technical Reference (S68X-2229), announced October 1987 and no longer offered by IBM; no copy at bitsavers, archive.org or the datasheet indexes, and MAME's source names no document. Hence the seven emulator-only entries, each carrying the five searched places and what each gave.
- Added: no new document. NEEDS-OCR: none.

OLD ENTRY WRONG
- The listed names' numerals (`(494-497)`, `(622-628)`, …) are DOSBox-X source lines, not document pages; the old dictionary gave the emulator as the pointer.
- The name "keyboard reset (250ms delay, LED flash)" contradicts both the document (which states no delay) and the code: `RESETDELAY` is 400 ms (`keyboard.cpp:45`). The row states 400 ms.

QUESTIONS
None. The check rules held for every row once the guard closures were written.

CALLEES
- Changed: `dosbox-x:KEYBOARD_AUX_DevStatus` from `open` to `none:accessor`. No entry holds its body as a region, so `open` left the 0xE9 call permanently open; it only reads state and returns a composed byte, and the 0xE9 note quotes its body anyway.
- Added: none; every other callee this slice calls was decided by slice 01.

One audit (`opt-postwork-auditor`, sonnet) ran over the review; its two findings were verified in the source and fixed: the 0xEB button argument was misread (it passes the current button state, not zero, which is the fourth argument), and the 0xFF scan-set row now says the keyboard *reports* set 1 through translation, quoting the reporting path.