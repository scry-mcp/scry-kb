SLICE dx-g7-gameblaster-01 — cms

FIXED 13 of the 13 lines the reader did not call `ok`:

- `gameblaster:register:0x00 agrees dosbox-x 3` — added `saa1099.cpp:374` to the verdict, so the places now show the address latch that `control_w` stores and that every `data_w` call reads (`390`) before storing into the selected register (`399-403`); "multiple data loads may follow" is carried by that latch.
- `gameblaster:register:0x02 agrees dosbox-x 2` — the sentence is advice to the programmer ("has to be written"), so row 2 is now `on: is`, carries the document's whole sentence, and its three `agrees` closures are gone; an `is` row owes no verdict.
- `gameblaster:register:0x03 agrees dosbox-x 2` — added `saa1099.cpp:396-403` as a region and to the verdict: the `switch (reg)` and the stores into the selected register are now cited beside `374` and `390`.
- the five `over` rows 1 (0x04, 0x06, 0x07, 0x0A, 0x0B) — added `include/inout.h:148` (read) or `:155` (write) and `iohandler.cpp:306-313` or `:316-324`, so `Install`'s range argument and the per-port registration loop show the sixteen/twelve ports.
- the five `over` rows 2 (0x04, 0x06, 0x07, 0x0A, 0x0B) — widened the quotes to include the handler and its switch: `106-111`+`117`, `97-104`, `106-115`+`117`.

KEPT 0 — the reader was right on every line.

CHECK
- cms: `rows check --partial` exit 0 (9 entries, 87 items, 0 open, 0 faults)

ALSO CHANGED — none: every row touched is one the reader refuted; the only non-row edits are two new regions (`saa1099.cpp:374` on 0x00, `396-403` on 0x03) that exist solely to carry the two rebuilt verdicts above. Regenerated `review-cms.txt`; wrote `corrector/corrections.tsv`.

QUESTIONS — for the record, not blocking: the reader's suggested remedy for 0x00 row 3 (cite `data_w` whole, `saa1099.cpp:386-470`) is unrepresentable, since a verdict place is capped at 12 lines and six places. The rebuilt verdict therefore rests on the latch store/read instead; if that cap is meant to admit a whole long body, the tool should say so.