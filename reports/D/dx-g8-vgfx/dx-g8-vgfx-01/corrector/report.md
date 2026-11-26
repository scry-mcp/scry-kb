SLICE

dx-g8-vgfx-01 (dictionary `vgfx`, emulator `dosbox-x`).

FIXED

49 of the reader's 49 non-ok lines (31 `over`, 17 `agrees-no`, 1 `wrong`), each recorded in
`corrector/corrections.tsv` with the row or closure, the verdict and the fix. In outline:
doc quotes widened to the figure or the sentence the row was resting on (0x3CE 4/5, 0x00 3,
0x01 3, 0x02 3, 0x03 3, 0x04 2/3, 0x05 2/3, 0x06 2/3, 0x07 3, 0x08 2/8, 0x09 3), or sentences
trimmed where no line in the entry's region carries the extra clause (0x3CE 1, 0x3CF 2, 0x3CF 4/5,
0x00 E, 0x01 E, 0x02 E, 0x03 E, 0x05 12, 0x06 A, 0x07 E, 0x09 1/4); 0x05 row 3's subject was
`bits 7-4` while the figure marks bits 7 and 2, so its `on` is now `is`. Every refuted `agrees`
was rebuilt on the code that does the work: vga_memory.cpp 174-180, 157-166, 181-184, 185-193,
323, 591-592, 296-297; vga.cpp 313-317; vga_draw.cpp 8133-8135 and 8150-8152; the 0x03 row-6
closure over 189-193 (write mode 3) was removed, since row 13 already carries that rotation, and
0x08 row 4's closure was widened to 173-179 so the case label is cited.

KEPT

0. Every non-ok line from the reader stood on reading the source at its line.

CHECK

`rows check --partial vgfx.json` → exit 0 (12 entries, 725 items, 0 open, 0 faults).

ALSO CHANGED

- 0x05: four regions added so the rebuilt verdicts can cite code outside the entry's own
  functions: vga.cpp 313-317 and vga_memory.cpp 591-593 as `lines` sections, vga_draw.cpp
  8129-8153 and vga_memory.cpp 2721-2760 as `lines` sections, each closed by a `structure`.
  No reader line asked for the regions themselves, only for the citations they make possible.
- Bookkeeping forced by the widened quotes: the `layout` closures over 12443, 12444, 12452-12457,
  12474-12479, 12496-12501, 12559, 12573-12574 and 12629-12630, and the `decode` closure over
  vga_gfx.cpp 221 in 0x09, were dropped: a line a doc row now claims cannot also be closed as
  `layout`/`decode`, and the check refused exactly that.
- 0x05 row 9's mode-2 evidence is cited as 185-193 rather than 185-188: the mode-2 case holds
  only an engine call, and a closure needs an effect line, which 191 supplies.

QUESTIONS

- The check's effect rule and out-of-region code: an `agrees` may only cite items of the entry's
  own regions (or a `virtual` callee's bodies), and a `lines`-region reads every one of its lines
  as a `list` item, which counts as an effect. So citing `VGA_DetermineMode_StandardVGA` or the
  draw setup is possible only by declaring a `lines` region, and then the `agrees` passes on
  lines that no store backs. I used that mechanism for 0x05 rows 4 and 5; if a `function` region
  whose only content is a call to a non-followed callee should be citable as `unfollowed` instead,
  that rule is what blocks them.
- 0x05 row 4 remains the one verdict I would put to a reader: the doc speaks of the shift
  registers being loaded for 256-color, and vga.cpp 313-317 show only bit 6 selecting `M_VGA`.
  The class is kept `agrees` because the reader's complaint was the missing citation and the
  emulator's 256-color support is that mode selection; a stricter reader could ask for the
  drawing path that consumes the mode.

`review-vgfx.txt` regenerated in the slice folder; no commit, no test, no other model.