SLICE dx-d4-01 (ports), dictionaries: `ports` (shared folder `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/pkg/knowledge_rows`)

FIXED 54 — every non-`ok` line of `reader.tsv`; 0 left. Record in `…/dx-d4-01/corrector/corrections.tsv`.
- 40 `place` notes (P/Q) on the 20 judged entries held only the handler pick at 183-184 / 245-246, never the call; each now cites `src/hardware/iohandler.cpp:239` / `:298` and says "a port that no device answers", so the callout case the reader named is inside the sentence and the call is inside the quote.
- 4 title rows (0x22..0x23, 0x22..0x24, 0x24..0x25, 0x70..0x7F row 1) named "index and data" while quoting the title only; the roles' lines were added (337-338, 1848-1849, 5113-5114, 7696 + 7703).
- 0x26..0x27 row 3: "at the index" now carries 6769-6770.
- 0x28..0x2A row 5: "open"/"close" dropped; the sentence now gives the unlocking sequence 6811-6814 spells out.
- 6 notes on 0028h-002Bh (0x22..0x2B R,S; 0x28..0x2A R,S,T; 0x24..0x29 T): narrowed to "When no device answers", because the integration device answers 0028h-002Ah when it is on; the two read notes also cite line 239.
- 0x66..0x67 R: `extra` → `differs` on row 1; 0x6B..0x6F S: `extra` → `absent` on row 1.

KEPT 0 — no verdict was wrong; every reader line is shown above, none refuted.

CHECK: ports `--partial` rc=0 (TOTAL entries 30, items 643, open 0, faults 0); the same dictionary whole, rc=0, same totals.

ALSO CHANGED 9 rows, none refuted by the reader, same slip repeated:
- P and Q of the four pilot entries in `entries.tsv` that the reader did not judge — 0x65, 0x66, 0x68, 0x69 (8 rows). They carried the identical generic `place` notes and the identical missing call; fixed the same way, so the dictionary does not keep one wording for 20 entries and another for 4.
- 0x65 row S (1 row): `extra` → `absent` on row 1. Official line 7015 (`0065h -W … set 'DIP switch S2' … stored in CMOS RAM`) speaks of a write of 0065h storing, so `extra` was false by the reader's own rule; the emulator stores nothing there.

No other `agrees`, `unfollowed` or negation in the slice needed a change: I read every `agrees` body (dma.cpp, pic.cpp, timer.cpp, keyboard.cpp, cmos.cpp) against its row and each quotes the store or the return it claims.

QUESTIONS: none.