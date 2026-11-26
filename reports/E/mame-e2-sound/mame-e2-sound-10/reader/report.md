SLICE mame-e2-sound-10 (es5506, 10 entries)

Rows read: 131 (131 of the entries' own rows), plus 22 `agrees mame <row>` closures and 67 closure verdicts (68 printed closure lines, two of them the same line closed twice) — 220 verdicts, all of them written to `reader.tsv`. Every one of the 1,010 quoted lines was compared against the real source at its pin (MAME `mame-mame0289`, capture `ES5506.raw.txt`) with white space folded: zero mismatches.

Verdict counts: ok 209, over 9, vs 1, agrees-no 1, wrong 0, unfollowed-no 0, party 0, unreadable 0.

Every line that is not `ok`:

- `es5506:register:0x78:write` row 1 — over: "the page register among them" is not in 185-189, which speak of the global registers only (true around: datasheet:ES5506.raw.txt 194-198).
- `es5506:register:0x68:write` row 4 — over: 1421-1424, 1498-1501, 1521-1524 show the callback read and no conversion; "without a callback it returns zero" is not in those lines (true around: mame:src/devices/sound/es5506.cpp 1365).
- `es5506:register:0x00..0x0F:write` row 20 — over: the test-bit condition comes from 551-552, outside the quote (true around: datasheet:ES5506.raw.txt 551-552).
- `es5506:register:0x00..0x0F:write` row 22 — over: 556-560 say the registers can be written and not read; the shift-out is 554-555, outside the quote (true around: datasheet:ES5506.raw.txt 554-555).
- `es5506:register:0x10..0x1F:write` row 13 — over: 561-563 give the same function as CH0 on port 1; the shift-out and test-bit condition are 554-555, outside the quote.
- `es5506:register:0x10..0x1F:write` row 14 — vs: an `extra` whose subject an official line speaks of; row 6 (datasheet:ES5506.raw.txt 425-426) says the engine overwrites a write to the accumulator, which is the note's second half.
- `es5506:register:0x20..0x2F:write` row 11 — over: 564-565 give the same function as CH0 on port 2; the shift-out and test-bit condition are 554-555, outside the quote.
- `es5506:register:0x30..0x3F:write` row 14 — over: 566-567 give the same function as CH0 on port 3; the shift-out and test-bit condition are 554-555, outside the quote.
- `es5506:register:0x30..0x3F:write` agrees mame 5 — agrees-no: 1129-1130 show only the store; the row's second half, that a non-zero value may be overwritten, is the countdown at mame:src/devices/sound/es5506.cpp 622, not cited.
- `es5506:register:0x40..0x4F:write` row 11 — over: 568-569 give the same function as CH0 on port 4; the shift-out and test-bit condition are 554-555, outside the quote.
- `es5506:register:0x50..0x5F:write` row 13 — over: 570-571 give the same function as CH0 on port 5; the shift-out and test-bit condition are 554-555, outside the quote.

Nothing else was edited; `times.tsv` holds the start and end stamps.