SLICE: mame-cpu-01 (lane mame-cpu, dictionary m68000-vectors, 24 entries)

FIXED: 29. These are all the non-`ok` lines of `reader.tsv`: 28 `over` and 1 `agrees-no`. The reader was right every time.
- `corrections.tsv` has one line per fix, with how it was fixed.
- Vector 0 row 8 (the initial program counter) now cites the store `m_pc = m_au` (line 145).
- Vector 0 row 102 now quotes `m68000.h:172`, which shows `m_da[16]` is the SSP slot.
- The handler-identity notes now quote the handler's header line and its `m68000.lst` line (vectors 5, 6, 7, 8, 32 to 37).
- The autovector notes (25 to 31) no longer say "default" or "acknowledge address". They say what lines 207 and 209-211 of `m68000.cpp` show.
- The TRAP #1 to #5 notes no longer claim that TRAP #n has low nibble n. They say what the handler does for a given low nibble.
- Vector 11 row 102 now says what the generator adds and what `init_decode_table` does with it. It no longer claims anything about every 0xFxxx opcode.

KEPT: 0.

CHECK:
- `rows check --partial` on m68000-vectors: exit 0, 24 entries, 0 faults, 0 open.
- I ran it with `rowsx.sh`, which uses this slice's tree, because the pinned tree lacks the m68000 files.
- `review-m68000-vectors.txt` is regenerated (exit 0). `corrector/check.txt` holds the check output.

ALSO CHANGED (rows no reader refuted):
- **Vector 0:**
  - Row 7's verdict adds `m68000.h:172`, so the SSP identity is in its lines.
  - New `extra` note, row 103: `m_pc` holds the fetched address plus 2 (lines 122 and 145). It is there because row 8 now cites the `m_pc` store.
- **Vector 8:** the verdicts of rows 2 and 3 now start at each handler's header line, so the lines show which instruction each privilege test belongs to.
- **Vectors 5 and 7:** the verdicts of rows 2 and 3 add the handler's header line.
- **Vector 32:** row 2's verdict adds the `trap_imm4` header (93922) and `m68000.lst` 751.
- **Vector 5:** the reader-refuted row 101 became two notes, 101 for DIVU and 102 for DIVS, because six quotes is the limit and eight were needed.

QUESTIONS:
- **Vector 3 rows 5 to 8 (address error).**
  - The manual only says the sequence and stacked information are "the same as for a bus error".
  - The lines naming the stacked items belong to vector 2, and the check refuses a line held or quoted by two entries. Closing them `elsewhere` and quoting them is refused too.
  - So row 5 is now one `is` row saying only what 4305-4306 say, and rows 6 to 8 are gone.
  - The per-item evidence moved to four `place` notes, 102 to 105, with the same quotes the old verdicts had.
  - Row 5 is now an `is` row, so it owes no verdict. The "agrees with the document" verdict for the stacked items in the address error handler is gone.
  - If you want that verdict back, one verdict cannot cover the seven stack writes, because the limit is 6 places a verdict.
- The writer's tree and the reader's tree differ. The reader's `reader/tree` lacks `m68000-decode.cpp` and the other four `m68000-*.cpp` and `m68000-head.h` files. I did not cite any of them.