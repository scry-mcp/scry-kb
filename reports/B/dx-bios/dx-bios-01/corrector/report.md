**SLICE:** dx-bios-01 (lane dx-bios, dictionaries int13 and int15).

**FIXED:** 94. These are all the non-`ok` lines of `reader.tsv`, each logged in `corrector/corrections.tsv`. The main fixes were:
- **Quotes widened:** 52 `over` items got the condition, the failing exit, the whole case for a negation, or the `Int13Status` value line (`include/bios_disk.h`) added.
- **Sentences trimmed where no quote could carry them:**
  - 0x13/0x08 row 38 (the fixed-disk-table negation, 81 lines).
  - 0x13/0x42 row 20 ("no maximum applied", about 100 lines).
  - 0x15/0x24 row 3 ("AL of 4 or more").
  - 0x15/0xC0 rows 12-14.
- **`wrong` rows corrected:** 0x13/0x04 row 24 and 0x13/0x05 row 19 (floppy and `(void)head` at `floppy.cpp:2741`, confirmed by grep), and 0x13/0x48 row 38 (a size below 0x1A fails).
- **Class changes:**
  - `absent` to `differs`: 0x13/0x0C and 0x13/0x11 (fixed answers), 0x13/0x17 row 15.
  - `extra` to `differs`: 0x13/0x0C, 0x13/0x11, 0x13/0x47. Where the row already had an `unfollowed`, I removed it, because two classes on one row are red.
  - 0x13/0x41 row 20 is deleted and became an `agrees` on row 4 over lines 484 and 865.
  - 0x13/0x48 rows 13-15: the `agrees` became one `differs` note per row (new rows 53-55), because the value comes from engine geometry calls.
- **Numeric-status `agrees`:** 0x13/0x08 row 5 and 0x13/0x16 row 7 now cite the enum line through a one-line region (see QUESTIONS).
- **Entries with new rows or a removed row:**
  - 0x13/0x02: new row 43.
  - 0x13/0x0C: new row 16 (renumbered `differs`).
  - 0x13/0x41: row 20 removed.
  - 0x13/0x48: new rows 53-55.
  - Row numbers elsewhere are unchanged.

**KEPT:** 0. The reader was right on every line.

**CHECK:** `rows check --partial` on `int13.json` is rc=0 (21 entries, 1526 items, faults 0). On `int15.json` it is rc=0 (7 entries, 359 items, faults 0). I read both exit codes from the full run after the last edit. `callees.json` is untouched. `review-int13.txt` and `review-int15.txt` are regenerated in the slice folder.

**ALSO CHANGED:** rows no reader refuted, all for the same slips (each is in `corrections.tsv` marked `ALSO`):
- 0x13/0x00 row 12: the "missing drive" half now cites the three `driveInactive` conditions, not the bare store at 67.
- 0x13/0x01 row 8: the "does not use DL" negation now cites the whole case 519-528.
- 0x13/0x02 rows 36, 38, 39 and 0x13/0x42 row 25: added the `Int13Status` value line (0x01, 0x80, 0x06) where the sentence says "status".
- 0x13/0x05 row 17 and 0x13/0x0C row 12: "charged with" became "the call is passed" (callee timing, same as the "access timing" rows).

**QUESTIONS:** none that block. Two rules of the check shaped the fixes:
- An `agrees` cannot cite an enum constant in a header: the check says "closes no listed item". I added a one-line region of `include/bios_disk.h` (line 84 in 0x13/0x08, line 89 in 0x13/0x16) so the `agrees` can cite it. If that is not wanted, those two verdicts have no way to show the numeric value.
- A line quoted by a note cannot also sit under a `parent` or `key` closure. This blocked citing cases 0-3 in 0x15/0x24 and made me drop the `build` closure over 369-370 and 266-267 in 0x13/0x02 and 0x13/0x42.