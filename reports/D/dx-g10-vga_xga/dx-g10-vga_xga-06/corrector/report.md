SLICE: `dx-g10-vga_xga-06`, lane `dx-g10-vga_xga`, dictionary `vga_xga` (26 entries read, 19 lines not `ok`), emulator dosbox-x.

FIXED: 19 (all of the reader's lines; none kept)

- `0xBEE8` row 15: quote `363` widened to `351-362` (the switch, its `read_sel++` and cases 0-10) plus `363`.
- `0xBEE8` row 18: the four `Power-On Default: Undefined` lines got their own doc row `3b` (quotes 9035, 9041, 9049, 9055); the reset note is now `differs` on `3b` and quotes the seeds at `3216-3219`, so row 3 keeps one class.
- `0xE8`, `0xEC`, `0xF0`, `0xF8`, `0xFC`, `0x104`, `0x108`, `0x10C` (`:read`) row 3: quote `3070-3072` added (the block that selects `r` as `line2d`/`poly2d`).
- `0x42E8` rows 6-8, `0x46E8` rows 4-5, `0x4AE8` rows 6-8, `0x82E9` row 4: each port entry now holds its handler's dispatch as a region with a `structure` closure (`XGA_Read` 3124-3198, `XGA_Write` 2491-3030), which is the range the reader named, so the sentence's "lands in the default branch" is evidenced without weakening it.

KEPT: 0.

CHECK: `vga_xga` `rows check --partial` rc=0 (`official lines 1359, owned by an entry 1359, owned by none 0; TOTAL entries 105, items 3730, open 0, faults 0`).

ALSO CHANGED (sweep, no reader line refuted them):
- The eight read-back notes' sentences: `0xE8`/`0xEC`/`0xF0` now name the 2D Line and 2D Polygon groups, because the widened quote shows `r.mono_pat` is returned for both; they named only the Line group.
- The seven port write notes (`0x42E8` 7/8, `0x46E8` 4/5, `0x4AE8` 6/7/8) now quote the whole default branch `3004-3028` in three quotes instead of `3004-3011` + `3028`, so their negations ("not stored", "not cleared") rest on the whole body.
- `0xBEE8` is not in `entries.tsv`: it is slice 03's entry, handed to this slice's reader by `merged.tsv` for keys `0x07`, `0x08`, `0x09`. Its rows 15 and 18 were fixed here because no other session's reader reported them (slices 03 and 05 read the entry and their lines were `ok` or already fixed).

Files left in the corrector folder: `corrections.tsv`; `review-vga_xga.txt` regenerated in the slice folder (rc=0, 105 entries).

QUESTIONS:
- Showing that a read or write at a port lands in the default branch needs the whole switch, but a `differs` note's quotes are capped at 12 lines and these switches are 75 and 540 lines. I answered by holding each switch as the entry's region plus a `structure` closure, which `rows check` accepts and `rows review` prints whole to the reader. Is a structure closure spanning a whole dispatch the intended answer, or should such a negation be dropped from the sentence instead?
- `0xBEE8` row 3's quotes include the power-on-default lines its sentence does not mention (the reader passed that row); row `3b` now quotes them again. Is a line quoted by two doc rows of one entry acceptable, or should row 3's quote be narrowed? The tool raises no fault on either form.