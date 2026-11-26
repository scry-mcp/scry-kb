SLICE: mame-e2-sound-03 (dictionary `k007232`, keys 0x00-0x09 and the merged 0x0A-0x0D).

FIXED: 7 — all seven reader `over` lines, each by adding the quote the reader named as the place the sentence is true:
- `k007232:register:0x05:write` rows 1 and 3, `k007232:register:0x0B:write` rows 1 and 3: added `k007232.cpp` 151-155, the body of `start()` where the pcmlimit test and the play/addr/counter stores are.
- `k007232:register:0x0C:write` row 1: added `k007232.h` 17 (the bind accessor the board uses) and `tmnt.cpp` 912 (a driver wiring the callback to its volume handler); sentence unchanged.
- `k007232:register:0x0D:write` rows 1 and 2: added `k007232.cpp` 216, which names `sound_stream_update`, the stream function the sentence calls the tester and the reader of the loop bits.

The quotes were stamped with `rows quote --stamp` (8 new digests), so no digest was typed.

KEPT: 0.

CHECK:
- `rows check --partial k007232.json` rc=0 ("TOTAL entries 14, items 132, open 0, faults 0")
- `rows check k007232.json` rc=0 (same totals)

ALSO CHANGED: none. The sweep over the other 23 rows found no repeated slip: the dictionary is `source: emulator`, so it holds no `agrees`, no `unfollowed` and no negation closed on a body; every other note's sentence rests on its quoted lines (the one hedge, "bits 4-5 are the frequency divider the code does not implement", is the TODO at line 132 quoted in its row).

Artifacts left in the folders: `corrector/corrections.tsv` and the regenerated `review-k007232.txt`.

QUESTIONS: none.