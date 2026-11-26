SLICE dx-g10-innova-02 (innova: `innova:register:0x1C` and the covering entry `innova:register:0x1D..0x1F`).

FIXED 0

KEPT 0 (the reader's 14 verdicts were all `ok`; no line was refuted, so there was no line to show the reader wrong)

CHECK innova rc=0 (`rows check --partial`, 15 entries, 501 items, 0 open, 0 faults)

ALSO CHANGED none. The sweep of the slice's one `agrees` (dosbox-x on row 3 of `0x1C`), its two negations (the read switch's cases and the write switch's default arm) and every note found no sentence saying more than its lines: the `agrees` chain ends at `envelope_counter` through `readENV`/`output`, and each negation cites the whole switch or default arm. I verified every quoted line at its pin myself (innova.cpp 40-55 and 97, sid.cpp 144-161 and 169-171, 249-251 and 608-611, envelope.cpp 225-228, envelope.h 303-306, MOS6581.raw.txt 625-636); `candidates.md` was not used as evidence. `review-innova.txt` was regenerated and is byte-identical to the writer's; `corrections.tsv` carries only its header.

QUESTIONS none.