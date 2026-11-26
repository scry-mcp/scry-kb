SLICE dx-d1-04 (lane dx-d1, dictionary `keys`): read 28 entries — `keys:input:f10` through `keys:input:pagedown`.

Rows read: 84 (row 1, row 2 and the `place` note of each entry). Closures read: 28 (`agrees dosbox-x 2`, one per entry). Total 112 judgements.

Verdict counts: `ok` 112; `over` 0; `wrong` 0; `vs` 0; `party` 0; `agrees-no` 0; `unfollowed-no` 0; `unreadable` 0.

Every line that is not `ok`: none.

What was checked, so the count is readable: each `doc` row was compared against its quoted `rbil61:INTERRUP.A` line in the list at its pin (lines 653-693, including the [Note1] paragraph at 737-740 for F11), and each emulator quote and each `agrees` against `dosbox-x:src/hardware/keyboard.cpp` at the cited lines. The decimal `ret` of every case equals the hex make code of its row (for example 1718 `ret=68` = 44h for F10; 1767 `ret=71` = 47h for Home), the dispatch quote 1917-1924 matches the file, and for the six `extend` cases (Home, Insert, Left, PgDn and the two F-key-free ones) the note's "E0h precedes the make code" is borne out by 1879-1880. The `agrees` on each value row cites the case's local assignment, which the format accepts as an effect and which 1880 (`KEYBOARD_AddBuffer(ret)`) confirms is the code sent.

Files written, in my folder only: `reader.tsv` (112 lines, five fields each) and `times.tsv` (`1795555815` start, `1795555972` end). No other file touched, no commit.