SLICE: mame-sup2-01 (lane mame-sup2). I fixed all 13 lines the reader did not mark `ok` and kept none. I have not re-run the reader on the corrected rows.

FIXED: 13
- `upd1990a-device`, `chip:device:upd1990a`:
  - Row 14 (`over`): the quote now covers lines 330-332. The sentence says "With commands input from the C0, C1 and C2 pins".
  - Row 27 (`vs`): it is now `differs` on row 19. The agreeing half (line 472) moved into its sentence, and the old `agrees` on row 19 was removed so the row owes one class.
  - `agrees` on row 21: it now cites 346-347 (the time counter clock is switched off) and 355-356 (the 8192 Hz divisor). In the pinned file the reader's 353-354 are lines 355-356. A new `extra` note, row 28, says the uPD1990A type gets 1024 Hz.
- `upd1990a`:
  - `0x02` row 6: the latch lines 198-204 were added to its quotes.
  - `0x03` row 4: lines 393-404 (the shift loop) were added, and "only" was dropped.
  - `0x03` row 6: it now quotes lines 447 and 453.
  - `0x03` row 5: the `extra` note was removed. A new doc row 8 quotes line 289 and is closed `agrees` on 393-404 and 406-408.
- `upd1990a-commands`:
  - `0x01` rows 5 and 6: they now quote line 479 (the "Test mode" heading) beside 491.
  - `0x02` row 7: the sentence says only what lines 396-397 say, the codes, with no command names.
  - `0x02` row 10: lines 257-259 (the load loop with `max_shift`) were added to its quotes.
  - `0x03` rows 7 and 8: they now read "In the function-mode output table" (see ALSO CHANGED).

KEPT: 0

CHECK (`rows check --partial`):
- `upd1990a-device`: exit 0
- `upd1990a`: exit 0
- `upd1990a-commands`: exit 0

ALSO CHANGED (no reader had refuted these):
- I added line 289 to the official range and region of `upd1990a`, line 447 to the same in `upd1990a`, and line 479 to the official range of `upd1990a-commands`. Each new line was added to its entry's region.
- `upd1990a-commands` `0x03` rows 7 and 8 no longer say "In test mode". The tool refuses a second entry quoting line 479 in the same dictionary, and `0x01` owns it. The wording is weaker than the datasheet's context. If the reader wants it back, 479 would have to move to a place all three entries can share.
- I re-read the other `agrees`, `unfollowed` and negations for the same slips and changed nothing else. The `0x02` row 9 note says test mode is left "only" on certain commands, but `device_reset` (line 89) also clears it, and the reader passed that row. The note cites only the `stb_w` condition at 210-217.

QUESTIONS: none.

Files are in `corrector/`:
- `corrections.tsv`
- `apply_all.py`: the script that applied the edits
- `backup/`: the three original dictionaries

The three `review-<dictionary>.txt` files in the slice folder were regenerated.