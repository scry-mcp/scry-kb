SLICE dx-int10-03 (dictionary `int10`, entries 0x10/0x12, 0x10/0x12/BL=0x30, 0x10/0x13, 0x10/0x18, 0x10/0x1A, 0x10/0x1B, 0x10/0x1C and its 0x00-0x02, 0x10/0x1D, 0x10/0x4F and 0x00-0x0A, 0x10/0x50 and its 0x00-0x01)

**FIXED (30)**

- 0x10/0x12 rows 1, 5, 7: sentence trimmed of "BL picks the function" (moved to place row 8, which quotes 508); quote 480 widened to 480-481 for the `reg_al` copy; quote 70-72 widened to 65-72 for "the mode read from the BIOS data".
- 0x10/0x12 parent closures 509-556, 557-558, 596-609, 610-616, 617-630, 631-644, 645-649, 650-667: the eight owners (BL=0x10, 0x20, 0x31-0x36) are entries no slice writes, so the closures were removed and rows 9-27 now describe cases 0x10, 0x20, 0x31, 0x32, 0x33, 0x34, 0x35 and 0x36 from their own lines.
- 0x10/0x12/BL=0x30: place row gains quote 559 (the case 0x30); row 8 gains quote 563-567 (the SVGA guard); the agrees on row 5 widened from 591-592 to 583-592 (the "next mode set" comment and both stores).
- 0x10/0x13 place row: quote 703 widened to 703-707.
- 0x10/0x1A place row: quote 749 widened to 749-752; row 13 quote 751 widened to 751-754.
- 0x10/0x1B: row 18 gains quote int10_misc.cpp 162-164; row 17C gains quote int10_misc.cpp 142; the agrees on row 3 replaced by `unfollowed 760` (the buffer fill is the engine call), with the 761 store left claimed by row 20's quote.
- 0x10/0x1C/0x00 place row: quote 771 widened to 771-772.
- 0x10/0x4F/0x00: closure of list line 5045 changed from `layout` to `key`.
- 0x10/0x4F/0x01: note 12's `row` changed from 2 to 6 (the bitfield line 5125 its subject comes from).
- 0x10/0x4F/0x02: quote 5240 widened to 5240-5241.
- 0x10/0x4F/0x06: agrees on row 4 (873, `reg_al`) replaced by `unfollowed 874`, where AH is set.
- 0x10/0x4F/0x07: quote 5450-5453 widened to 5450-5454.
- 0x10/0x4F/0x08: row 9 gains quote 908; row 7 gains quotes 897 and 918; row 10's subject changed from `out AH` to `does`; agrees 917-927 added on row 2 for the 01h get half.

**KEPT (3)**

- ibm-pc:call:0x10/0x12/0x00, /0x01, /0x02, each with the same line: writer.md says "When the document gives one row or one sentence for several keys ... the entry is one ranged key (`32..47`, `0x00..0x02`), written once, not one entry per key with the others left as notes of the emulator ... If your list holds such keys one by one, write the ranged entry, and say in your report which listed keys it replaces." The one section is `0x10/0x12/BL=0x30` (rows 2 and its agrees), and new-emulator.md says a call key's third part is AH or AL, which AH=12h does not select; the writer's report names the three keys it replaced.

**CHECK**

- int10: `rows check --partial` exit 0 (`TOTAL entries 82, items 4207, open 0, faults 0`). Without `--partial` the dictionary exits 1 on eight faults in 0x10/0x05/0x81-83, entries of another slice, which name owners without the `ibm-pc:call:` scope; none of this slice's entries faults either way.

**ALSO CHANGED**

- 0x10/0x4F/0x01: `unfollowed 824` added on row 2. Moving note 12 to row 6, as the reader asked, left row 2 without a verdict, and row 2's inputs are handed to the engine at 824.
- 0x10/0x12: rows 9-27 are new notes, one group per unwritten BL variant; they are the replacement for the eight owner closures the reader refused.
- 0x10/0x1B row 20 now claims line 761, which the removed agrees closure had claimed.

**QUESTIONS**

- The eight unwritten variants raise a rule tension: new-emulator.md and KE2g count a `parent` owner no dictionary holds as owed under `--partial`, so those closures were legal for the tool, while the reader rule ("an owner named in `parent` is an entry that holds those lines") makes them wrong. I took the reader's side and made the entry hold its own lines; if variants of one call are meant to be written as separate entries, the dispatch of `0x10/0x12/0x00`-`/0x02` should say so, because the same fold was applied at BL=0x30.
- Out of my scope and worth a card: the `parent` closures of `ibm-pc:call:0x10/0x05/0x81`-`0x83` (dx-int10-01's entries, lines 147-150, 154-156, 157-159) name their owners without the `ibm-pc:call:` prefix. They are the same slip the reader found in my slice and make the dictionary fail `rows check` without `--partial`.