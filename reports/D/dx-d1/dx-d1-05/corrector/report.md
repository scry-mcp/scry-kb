**SLICE** dx-d1-05 (keys, pageup to z, and the three mouse buttons)

**FIXED** 0. The reader read 93 lines over the 24 entries and judged every one `ok`; no row, closure or quote needed a change.

**KEPT** 0. No reader line was refuted, so no entry was kept against a verdict.

**CHECK** keys: `rows check --partial` rc=0 (80 entries, 374 items, open 0, faults 0).

**ALSO CHANGED** No row was edited; the dictionary `keys.json` and `callees.json` are untouched, and the slice's `review-keys.txt` was regenerated from the dictionary as it stands (`rows review`, rc=0). The second pass over the slice's own verdicts found nothing to correct either: the 21 keyboard `agrees` on the value rows were re-checked mechanically against their RBIL cell and their `KEYBOARD_AddKey1` `ret=` at the pin (21 of 21 agree), the mouse rows were re-read against `mouse.cpp` 1217-1265 at the pin (the two switches, the early returns, the AUX branch and its `KEYBOARD_AUX_Event` all say what the rows say), and the pageup/right/up `extend` sentences match 1768-1769, 1771, 1879-1880.

**QUESTIONS** Two documents disagree, and I did not resolve it. The mandate says this last message is in English; the global rules say every word to the owner is in Spanish. I followed the mandate, as the reader before me did. Dime si prefieres que estos informes salgan en español y lo cambio en los próximos.

Files left in the corrector folder: `corrections.tsv` (one line recording the empty set, with how each second-pass check was made); `review-keys.txt` is in the slice folder.