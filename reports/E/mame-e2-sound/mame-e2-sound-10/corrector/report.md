SLICE: mame-e2-sound-10 (es5506, 10 entries; 221 reader lines, 11 refuted)

FIXED: 11
- `es5506:register:0x78:write` row 1 — quote widened to 185-194, so the 2.1 heading under "2 THE GLOBAL REGISTERS" carries "the page register among them".
- `es5506:register:0x68:write` row 4 — quotes added at 1365, 1442 and 1517, the `result = 0` each read function returns when the callback is unset; the three callback reads stay cited.
- `es5506:register:0x00..0x0F:write` row 20 — quotes 551-552 (test-bit condition) and 554-555 (shift-out).
- `es5506:register:0x00..0x0F:write` row 22 — quote 554-555 added beside 556-560, which holds "can be written".
- `es5506:register:0x10..0x1F:write` row 13 — sentence trimmed to the test access 561-563 state. Lines 554-555 belong to the 0x00..0x0F entry's official region (one owner per line, checked by `official.entry_faults`), so they cannot be quoted here.
- `es5506:register:0x10..0x1F:write` row 14 — sentence trimmed to the address-accumulator store (1201-1204); the engine's rewrite is doc row 6 ("may be overwritten"), quoted 425-426, so it cannot be an `extra`.
- `es5506:register:0x20..0x2F:write` row 11 — same trim as channel 1 (564-565).
- `es5506:register:0x30..0x3F:write` row 14 — same trim (566-567).
- `es5506:register:0x30..0x3F:write` agrees on row 5 — the overwrite clause moved to doc row 4, whose quote 468-471 holds it; row 5 now states the store alone, which 1129-1130 shows.
- `es5506:register:0x40..0x4F:write` row 11 — same trim (568-569).
- `es5506:register:0x50..0x5F:write` row 13 — same trim (570-571).

KEPT: 0

CHECK: es5506 exit 0 (`rows check --partial`: 10 entries, 568 items, 0 open, 0 faults).

ALSO CHANGED:
- `es5506:register:0x30..0x3F:write` doc row 4, which the reader did not refute: it now carries "a non-zero value may be overwritten", moved from row 5. An `agrees` closure cannot cite line 622 (outside every region: a standalone closure there is "closes no listed item", and quoting it outside the region is red), so the write row could not show that half; the advice row already quotes the sentence at 468-471 and owes no verdict.
- 13 quote digests stamped with `rows quote --stamp` for the quotes added or rebuilt above; no other quote changed.

QUESTIONS:
- In `0x20..0x2F`, the `agrees` on row 9 cites both 1208 (`o4n1`) and 1213 (`o3n1`), while row 9 is the write row of O4(n-1) alone; the store of `o3n1` has no write row of its own. The reader passed it, so I left it. If "an `agrees` whose code does more than the row says gets an `extra` note" applies to a second register's store, that entry needs a write row for O3(n-1) and the closure split.
- The shift-out of every channel register is documented once (554-555) inside the 0x00..0x0F entry's region, so the channel 1-5 write rows can only say "in the same way as channel 0's". If a doc row should rest partly on lines another entry owns, the `links` field or a shared official region is the mechanism, and today it does not carry that.