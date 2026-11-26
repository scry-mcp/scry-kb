SLICE: mame-snd1-01

FIXED: 18 of the 22 non-`ok` lines of `reader.tsv`. Fourteen were `over`, two `vs` and two `agrees-no`.

KEPT: 4 `unfollowed-no` closures, all with the same line that shows the reader wrong. If I turn each closure into `agrees`, `rows check` fails with "its lines hold no effect, only branch, call". The calls go to `set_sample_rate` or the port callbacks, which are engine callees. The output is in `corrector/kept-evidence.txt`.
- `ay8910-device`, rows 26 and 27: `ay8910.cpp:1342-1349`.
- `ay8910:register:0x07`, row 3: `ay8910.cpp:959-971`.
- `ay8910:register:0x0E..0x0F`, row 2: the port A branch `996-1007`. The port B branch moved to a new note (see ALSO CHANGED).

CHECK: `rows check --partial` exits 0 for all seven dictionaries: `ay8910-device`, `ay8910`, `okim6295-device`, `okim6295`, `okim6295-commands`, `msm5205-device` and `msm5205`. The output of each is in `corrector/check-<dictionary>.txt`. I did not run the check without `--partial`.

ALSO CHANGED (no reader refuted these, and it is the sweep the mandate asks for):
- `ay8910-device`, row 35: added `1451` (the AY8914 mask is applied there), the same slip as the AY8910 line the reader flagged.
- `ay8910:register:0x0E..0x0F`: the port B write (R17) has no official line, so it now has its own `extra` note 102 on `ay8910.cpp:1008-1018`.
- `okim6295:register:0x00:write`:
  - Row 101: added the quote `234-235`, so "second byte" is shown.
  - Rows 2 and 4: the `agrees` gained the place `235-238`.
- `okim6295-commands`, `0x00..0x7F` and `0x80..0xFF`:
  - A byte is a stop, or the first byte of a start, only when no phrase is pending. That condition was missing from both entries, so each got an `extra` note (102 and 101).
  - The `parent` closures were narrowed from `235-293` to `236-293`, so line 235 is claimed once.
- `msm5205:register:0x01`: doc row 2 is split into 2A (the pin outputs a signal, `agrees` on `168-169`) and 2B (its frequency, `unfollowed` on `334-335`). The doc quote is the same.
- `msm5205-device`: row 104 changed from `extra` to `differs` on doc row 3, and the `unfollowed` closure on row 3 at `357` was removed so the row has one class.

I also wrote `corrections.tsv` (22 lines) and regenerated the seven `review-<dictionary>.txt` files in the slice folder. I did not touch `callees.json`.

QUESTIONS: none.