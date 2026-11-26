# kbc8042, slice dx-g9-kbc8042-02

This slice is the lane's last eight listed entries: the keyboard's Reset (0xFF) and the seven
PS/2-mouse commands (0xE6..0xEC). With it the dictionary holds all 36 entries of the lane.

## Entries

- Written: 8, every entry closing under `rows check --partial`.
  kbc8042:register:0xFF, 0xEC, 0xEB, 0xEA, 0xE9, 0xE8, 0xE7, 0xE6.
- Not written: none.
- 0xFF is one entry: the keyboard's Reset has three doc rows from the maker's guide, and a
  0xFF delivered to the auxiliary device is an `extra` note in it (the old dictionary and the
  candidate list split the byte in two, but a key of this kind is written once).

## Rows

- 20 rows: 3 of the document, 17 of dosbox-x.
- Notes of dosbox-x by class: 2 `differs` (the two halves of the Reset paragraph), 15 `extra`,
  0 `absent`, 0 `place`.
- Closures: 27 `structure` (the guards and the case path of every aux case, shared with the
  slice's eight entries); no `agrees` or `unfollowed` in this slice.

## Callees

- Added: none.
- Changed: `dosbox-x:KEYBOARD_AUX_DevStatus` from `open` to `none:accessor`. Its body returns a
  composed byte and reads state only; no entry holds it as a region, so `open` left the call at
  0xE9 permanently unclosed. The note on 0xE9 quotes the body anyway, so the status bits are
  still shown.
- Every other callee this slice calls (KEYBOARD_AddBuffer, KEYBOARD_Add8042Response,
  KEYBOARD_Reset, KEYBOARD_SetLEDs, KEYBOARD_ResetDelay, PIC_AddEvent, Mouse_AutoLock,
  AUX_Reset, ChangeMouseReportRate, KEYBOARD_AUX_Event, LOG) was already decided by slice 01.

## Documents

- Used: IBM Personal System/2 Hardware Interface Technical Reference, May 1988, already in the
  lane's document table as `PS2-HITR.raw.txt`. This slice added the capture range 16093-16103
  (the Reset paragraph) to the dictionary header's `official`, and amended `covers` to say that
  the auxiliary-device commands have no document.
- Not found: the auxiliary-device command set is in IBM's Personal System/2 Mouse Technical
  Reference (S68X-2229), which IBM announced in October 1987 and no longer offers; no copy is
  published online. The five `searched` places are recorded in each of the seven emulator
  entries: MAME's source names no document; the maker's publication is out of print; bitsavers
  holds no mouse manual; the scanned hardware interface reference editions on archive.org hold
  no auxiliary-device command list; the datasheet indexes name no IBM mouse manual.
- NEEDS-OCR: none. No new document was added.
