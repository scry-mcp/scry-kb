SLICE: core-board2-02 (dictionaries `mc146818`, `mc6845-device`, `mc6845`; 22 entries)

FIXED: 32 of the reader's 32 non-`ok` verdicts (13 `agrees-no`, 15 `over`, 4 `vs`). The how is in `corrector/corrections.tsv`.
- Twelve `mc6845` notes (the register read returns 0): the quotes now include the whole `register_r` switch, and the sentence says no case names the register.
- One `mc146818` and one `mc6845` row: the `agrees` now cites more code. The `mc146818` row is 0x0C row 7 (`update_timer` lines were added as regions). The `mc6845` row is 0x0A row 9.
- 0x0C row 6 and 0x0E row 4 (doc rows): the sentence now says "stored" and that the purpose is the document's.
- 0x0D row 4 (MAME note 106): class changed from `absent` to `differs`.
- Three `mc6845` verdicts changed class, which removes the `agrees` closures for those rows:
  - 0x0A row 6 (MAME): the lines do not show Table 4's rates, so it is now a `differs` note.
  - 0x0E row 3 (DOSBox-X): all 8 bits of each half come back, so it is now a `differs` note.
  - 0x03 row 7 (DOSBox-X): the lines do not show an absent HS for width 0, so it is now a `differs` note.
- Three rewrites:
  - 0x08 notes 102 and 103: rewritten against rows 4 and 5.
  - 0x10 note 102: changed from `extra` to `differs` on row 4.
  - 0x10 notes 201 and 203 and `mc146818` 0x0E..0x3F note 202: sentences trimmed or quotes added.
- `mc146818` 0x0E..0x3F row 3 (both emulators): the `agrees` now cites the start of the update cycle beside the unconditional RAM arms. For MAME that is line 134; for DOSBox-X it is lines 431-435. Both were added as regions.

KEPT: 0, I agreed with every complaint.

CHECK (`rows check --partial`): `mc146818` exit 0, `mc6845-device` exit 0, `mc6845` exit 0. I regenerated `review-mc146818.txt`, `review-mc6845-device.txt` and `review-mc6845.txt` in the slice folder.

ALSO CHANGED (rows no reader refuted):
- `mc6845` 0x0A row 5, MAME: added a closure on 791-801. The row speaks of all of Table 4, and the cited arms covered only the first two modes.
- `mc6845` 0x0E row 3, MAME: added a closure on 240. The "14-bit" half is shown by the 6-bit mask on the store, not by the read lines.
- `mc6845` 0x10 row 2, MAME: added a closure on 736 (`& 0x3fff`), for the same reason.

QUESTIONS:
- `mc146818` 0x0D note 205 (DOSBox-X, row 4) is still `absent`, which the reader accepted. It has the same shape as the MAME note I had to change to `differs`. I left it because nothing I could cite shows a forced VRT; the reader may want to look at it again.
- 0x0A row 6 (MAME) is now `differs`. The doc's "1/16 field rate" can be read as a period or as a frequency, and I took MAME's flip every 16 or 32 calls as a departure. If the owner reads it the other way, it is an `agrees` again.