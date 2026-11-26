SLICE mame-e2-sound-05 (nes_apu)

FIXED 16

- 0x4000 row 3 — quote 301-302 widened to 301-304; the else at 303-304 holds the decayed level the sentence names.
- 0x4000 row 8 — added `emumem_hedp.cpp:105`, the write delegate's `offset - m_address_base`; the reader's line 15 is the read delegate.
- 0x4001 row 4 — added 295-299 (`phaseacc += freq >> 16`) and 531 (freq built as `period << 16`), where a larger value is longer.
- 0x4004 row 3 — as 0x4000 row 3.
- 0x4005 row 4 — as 0x4001 row 4.
- 0x4008 row 3 — added 340-341 (the length-counter hold) and 770-780 (the per-sample call).
- 0x4008 row 5 — added 568 (WRC3 case label), `nes_defs.h:127` (WRC3 = 0x0B) and 770-780 (the caller).
- 0x4009 row 2 — added `rp2a03.cpp:22` and `emumem_hedp.cpp:105` (write path), which show offset 9 never matching 0x4009.
- 0x400A row 2 — added 770-780, the loop that calls `apu_triangle` each sample.
- 0x400B row 2 — added 87 (`samps_per_sync`), 114 (frame clocks) and 770-780, which make the 240th of a frame in renderer calls.
- 0x400D row 2 — as 0x4009 row 2.
- 0x400E row 5 — added 413 (the call), `nes_apu.h:63` (the base virtual) and `nes_apu.h:104` (the override).
- 0x4015 write row 1 — 705-706 widened to 705-713, which holds the DMC enable and `apu_dpcmreset`.
- 0x4015 write row 2 — the negation now cites the whole case in five quotes (669-721); text says "counters" (the triangle zeroes two).
- 0x4015 read row 1 — added 740-747, the tests of bits 1-3.
- 0x4017 row 2 — the negation now cites the whole case as 648-659 and 660-667.

KEPT 0

CHECK nes_apu rc=0 (TOTAL entries 23, items 136, open 0, faults 0)

ALSO CHANGED (rows the reader passed, same slip)

- 0x4001 row 3 and 0x4005 row 3 — the quote held only the sweep's guard; added 273-284, the block it guards.
- 0x4009 row 1 and 0x400D row 1 — `emumem_hedp.cpp:15` (read delegate) changed to :105, the write delegate, for the same reason as the refuted row 2.
- 0x400C row 3 — the quote held only the table index; added 385-388, the phase that uses it as the step interval.

QUESTIONS None.

Files left in the corrector folder: `corrections.tsv`. The slice folder's `review-nes_apu.txt` was regenerated from the corrected dictionary.