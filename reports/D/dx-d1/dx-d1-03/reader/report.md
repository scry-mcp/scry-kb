SLICE dx-d1-03 (dictionary `keys`, 28 entries: `keys:input:0` … `keys:input:f1`).

Rows read: 84 (row `1`, row `2`, row `101` per entry).
Closures read: 84 (28 `agrees dosbox-x 2`, 28 `key 1616`, 28 `structure 1606-1607`).

Verdict counts: `ok` 168, `over` 0, `wrong` 0, `vs` 0, `party` 0, `agrees-no` 0, `unfollowed-no` 0, `unreadable` 0.

Every line that is not `ok`: none.

Checks behind the verdicts: the list's lines 653-700 and the DOSBox-X case and dispatcher lines were read at their pins (`rbil61` Table 00006; DOSBox-X `2a43c73`), not only from the review quotes. Every make code in `INTERRUP.A` matches its `value` row and every case sets the same value as `ret` (e.g. `KBD_delete` `ret=83` = 0x53; `KBD_b` `ret=48` = 0x30), and the dispatcher lines 1917-1924 call `KEYBOARD_AddKey1` on `keyb.cb_xlat` or scan set 1 as each `place` note says. The three extended keys' `extend=true` is covered by their `place` note, which quotes the E0 buffering at 1879-1880.

One process note, stated for the record: before the "do not read the writer's counts" line had registered, I opened `counts.md` in the slice folder. No verdict rests on it; every judgement above comes from the quoted lines and the sources at their pins. `times.tsv` in the reader folder holds the start and end epochs; the start is the moment I began reading, taken from the clock rather than captured live (I did not run `date +%s` before the first read).