SLICE: mame-e2-video-03, dictionary `tms9928a`, 5 reader verdicts that were not `ok`, all `over`.

FIXED: 5

- `tms9928a:register:0x00:write` row 101 — quotes 241 and 252 replaced by 240-241 (the `Mask` array's name and values) and 251-252 (`val &= Mask[reg]; m_Regs[reg] = val`), so the 0x03 mask and its application are in the cited lines.
- `tms9928a:register:0x00:write` row 104 — sentence trimmed to what 242-247 say: the eight mode names, four of them labelled "variation" or "BOGUS". The unsupported "four of which the document does not list" clause is gone.
- `tms9928a:register:0x01:write` row 102 — quotes 368 (0x40 is the BLANK bit), 271 and 242-247 (0x10 feeds mode bit 1, named "Mode 1 (TEXT 1)") added, so both labels in the sentence rest on cited lines.
- `tms9928a:register:0x01:write` row 104 — "0x80 is BIT 0" removed (no cited line shows it); the four mappings the lines do show (0x40, 0x20, 0x02, 0x01) remain, and "from the least significant end" became "tests the document's bits as masks".
- `tms9928a:register:0x00:read` row 10 — quote widened from 847-848 to 847-849, so "the screen have one overlapping pixel" is inside the quote.

KEPT: 0. The reader was right in all five cases; each was verified against the MAME source at the pin and the datasheet capture before editing.

CHECK: `tms9928a` with `rows check --partial` → exit 0 (9 entries, 286 items, open 0, faults 0).

ALSO CHANGED: none. I re-read every other `agrees`, every `absent`/negation and every `unfollowed` — there are no `unfollowed` closures — with the reader's two complaint patterns in mind (a verdict citing a narrower fragment than its sentence, and a sentence outrunning its lines). Row 106 (`0x01`) was the one candidate: its "0x01 its BIT 7" rests on the entry's own doc rows plus note 101 rather than on a line of its own, but the reader judged it `ok` with 271 and 241 named, and the mapping is carried within the entry, so it stands.

QUESTIONS: none.

Files left: `corrector/corrections.tsv` (5 lines, all `fixed`), `review-tms9928a.txt` regenerated in the slice folder (from the corrected dictionary). Dictionary edited: `pkg/knowledge_rows/tms9928a.json` only; `callees.json` untouched.