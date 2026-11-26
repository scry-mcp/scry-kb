SLICE dx-g10-wss-01 (dictionary wss, 25 entries)

FIXED 14: every non-ok line of `reader.tsv` was right and is corrected.

- `wss:register:0x04` row 9: dropped the negation no cited line shows; note now says only what 513 and 477 store and return.
- `wss:register:0x09` row 4: quote widened to 2489-2501, split as 2489-2497 and 2498-2501 (13 lines would break the 12-line limit); official region widened to 2467-2501.
- `wss:register:0x09` row 7: dropped the inference; sentence now says the write reads PEN and PPIO and never SDC, over the whole case 524-535 plus 536-540.
- `wss:register:0x0A` row 5: dropped "so no dither is added".
- `wss:register:0x0B` row 6: the empty case is the drop the doc row states; the differs note became a closure `agrees`/`nothing` over 548-551 on row 4.
- `wss:register:0x0E` agrees dosbox-x 5: I14 has its own case; the agrees now cites 559-560 and the entry's region is `case CS4231_PLAYCNTM`.
- `wss:register:0x10` rows 6 and 7: dropped the two negations the case cannot show.
- `wss:register:0x11` row 6: the emulator's APAR is bit 3 (`include/cs4231.h:135`); `on` and the sentence now say bit 3 and the header line is quoted.
- `wss:register:0x16` row 4 and `wss:register:0x1B` row 4: added the write store at 594.
- `wss:register:0x18` row 4: dropped "and sets no CI"; row 5: removed the extra, the document speaks of it and the agrees on row 3 closes 602-606.
- `wss:register:0x19` row 5: removed the extra, row 3 of the document speaks of it.

KEPT 0.

CHECK: wss.json `rows check --partial` = 0 (25 entries, 1020 items, 0 open, 0 faults).

ALSO CHANGED (no reader refuted these; each follows from a fix):
- `wss:register:0x0E` emulator region moved from `case default` to `case CS4231_PLAYCNTM`, or the corrected agrees would sit outside the region.
- New extra note `wss:register:0x0E` row 6 over 561: once the agrees moved, the count store at 561 was owed by no row; no official line speaks of the write reloading the current count.
- `wss:register:0x09` entry regions and the header's official ranges widened to match the SDC quote.

Files: `corrector/corrections.tsv`, `review-wss.txt` regenerated in the slice folder (2682 lines), `corrector/check-final.txt`.

QUESTIONS: none.