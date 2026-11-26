**SLICE** dx-d4-04 (lane dx-d4, dictionary `ports`, ports 0170h-0237h).

**FIXED** 63 reader verdicts (60 `over`, 3 `wrong`), across 29 entries; every one is a line in `corrector/corrections.tsv` with how it was fixed. The repairs were of three kinds: quotes widened or moved to the lines the sentence actually draws on (doc rows), the routing to `IO_ReadBlocked`/`IO_WriteBlocked` cited (`iohandler.cpp 183-184, 239` and `245-246, 298`) plus the default `sbbase = 220` conf lines for the emulator notes, and sentences trimmed where no cited body could carry them (`command block` in the HDI sections, `no 01F4h`-style claims now resting on the register list, `there is no started state`). One row was split (0x200..0x2FF), one closure was moved into a row (rbil 1256 into row 9 of 0x220..0x22F), and the absent note of 0x20C..0x20F was trimmed to the one whole body it may cite.

**KEPT** 0.

**CHECK** `ports` — `rows check --partial` rc=0 (TOTAL entries 120, items 3002, open 0, faults 0). The full `rows check` without `--partial` is also rc=0.

**ALSO CHANGED** (rows no reader refuted, same slip the reader's complaints describe):
- 0x1F8 R/S: the read/write notes cited only the fallback body; added the routing lines, as for every other unanswered port.
- 0x200 R/S: same routing, plus the PS/1 caveat the reader raised for 0200h in 0x200..0x20F.
- 0x22B R/S: same routing; its write note claimed `IO_WriteBlocked` while the Sound Blaster installs base+0Bh.
- 0x22C E/S and 0x22F E/S: added the `sbbase = 220` conf lines; 0x22C's and 0x22F's write notes claimed a write reached `IO_WriteBlocked` when the Sound Blaster's handler takes it, and now say what that handler does (DSP write data; the logging default case).
- 0x210..0x211: dropped the two `sblaster.cpp` regions (4361-4371, 4381-4383) whose only claimant was the rewritten E note, so the coverage has no unclaimed items there.

**QUESTIONS**
1. `absent` may cite only one whole body, so it cannot also cite the routing line 298 the reader asked for. I trimmed 0x20C..0x20F S to what the empty write body shows and left the routing in the entry's place note Q; a reader wanting both in one row cannot be satisfied. Should `absent` accept a second cited place for the route?

Files left: `corrector/corrections.tsv`, and the slice folder's `review-ports.txt` regenerated from the final dictionary. The dictionary was edited in place; no commit, no test, no other model.