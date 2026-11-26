SLICE: core-z80-01 (lane core-z80), dictionary `z80-vectors`, emulator mame.

FIXED: 1
- `z80:vector:0x66` row 113 (`over`). The sentence said take_nmi "charges five cycles", but the quoted lines (z80.lst 897-898) hold only `m_r++;` and `+ 5`. They never say cycles. I reworded the sentence to "has a `+ 5` step" and left the quotes as they were. The first rewrite pushed the row over the 30-word limit, which made the tool drop it, so I trimmed two words and it is back in.

KEPT: 0

CHECK:
- `z80-vectors`: `rows check --partial` exit 0 (9 entries, 166 items, open 0, faults 0).

ALSO CHANGED: none.

I looked again at the rest of the slice for the same slip, which is reading a bare `+ N` as cycles.
- There are no other negations or "only" claims in the dictionary except row 111, which the reader accepted.
- Two `unseen` closure reasons still mention cycles. The 0x00-region closure at z80.lst 93 says "one wait cycle", and the 0x38 closure at z80.lst 979 says "five cycles added for the restart". The reader left both `ok`, and I left them. They are closure reasons rather than sentences a reply would show. The 979 one sits in `take_interrupt`, where the same function labels its other `+ N` steps as cycles in comments.

QUESTIONS: none.

I wrote `corrections.tsv` and the check output in `corrector/`, and regenerated `review-z80-vectors.txt` in the slice folder. A first `rows check` run failed on a relative path I passed (rc=3) before the real run.