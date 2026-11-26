SLICE: dx-d3-04 (dictionary `bda`, 27 entries)

FIXED (1):
- `bda` `ibm-pc:memory:0040:00D0` row 2 (the Tandy DAC note). The reader was right: the sentence's second half, "updates it with the remaining length as the transfer proceeds", was not shown by the quoted lines, which held only the store at transfer setup. I rewrote the sentence to what the code does ("stores a Tandy DAC transfer's buffer length at 0x4D0, then replaces it at each buffer setup with the part of the buffer past the segment boundary") and widened the quotes from `3038-3049` + `2944` to `3039-3050` (the store of CX and the call into setup), `2941-2944` (the calculation and the store with its own "remaining buffer length" comment), `2984-2995` and `2996-3002` (the IRQ path that starts the next buffer and so runs the setup again, which is where the update happens).

KEPT (0).

CHECK: `bda` rc=0 (`TOTAL entries 117, items 1374, open 0, faults 0`).

ALSO CHANGED: none. The second sweep found no repetition of the same slip: the slice holds no `agrees` and no `unfollowed` closures at all, only `place` rows quoting `BDA(x)` at `6320-6322` and four `extra` notes (`0xD0`, `0xD2`, `0xD4`, `0xD6`), each of whose sentences I checked against its quoted lines and found carried by them (the D2 delay/amplitude/recording-bit stores at `3038-3049` and `2974-2977`; the D4 page store at `2939` and the `0xFF` test at `10494`; the D6 vector save at `2908` and restore at `3012`). The three negations ("used by VGA initialization only") are inside the quoted RBList text itself and the reader passed those rows.

QUESTIONS: none. `review-bda.txt` regenerated in the slice folder; `corrections.tsv` written in the corrector folder; no callee decision touched.