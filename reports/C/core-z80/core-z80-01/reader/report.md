SLICE core-z80-01 (lane core-z80): dictionary z80-vectors, emulator mame, 9 entries.

- **Rows read:** 53, made of 38 `doc` rows and 15 MAME notes.
- **Closures read:** 20 `agrees` closures and 0 `unfollowed`. I also read the 22 other closures (structure, unseen, log, layout, electrical, decode) as part of the evidence.
- **Verdicts:** 52 rows plus 20 closures are `ok`, which is 72 lines. `over` is 1. `wrong`, `vs`, `party`, `agrees-no`, `unfollowed-no` and `unreadable` are 0. `reader.tsv` has 73 lines, one per row and per `agrees` closure.
- **Checks:** I read the quoted lines and the surrounding code. I ran no emulator and no test.

Lines that are not `ok`:

- `z80-vectors z80:vector:0x66 111`: wait, that row is `ok`. The line is row 113.
- `z80-vectors z80:vector:0x66 113 over`: the sentence says take_nmi "charges five cycles". The quoted lines (z80.lst 897-898) hold only `m_r++;` and `+ 5`, and nothing in them says cycles. The wider source supports it: the comments "'interrupt latency' cycles" before `+ 2` and "CALL opcode timing" before `+ 5` in `take_interrupt`. (true around: z80.lst:949-951,962-963). The fix is a wider quote or wording closer to the lines.

The `unseen` closures at z80.lst 93 and 979 give timing reasons ("one wait cycle", "five cycles") that rest on the same bare `+ N`. I left them `ok`, because they are closure reasons and not sentences a reply would show.

`reader.tsv` and `times.tsv` are in the reader folder.