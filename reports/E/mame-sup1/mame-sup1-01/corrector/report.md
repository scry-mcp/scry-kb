SLICE: mame-sup1-01

FIXED: 38 of the 38 non-`ok` lines in `reader.tsv`. They are listed in `corrector/corrections.tsv`.

KEPT: 0.
- The class `extra` of i8255-device row 118 stayed. Its sentence was trimmed to the setters' stores; the official lines use INTE only as a condition of INTR and never say how it is stored.
- 0x00 write row 104 and 0x01 write row 104 came back as `differs` naming row 2, not the `absent` the reader suggested. One row takes one class, and the agreeing half sits in the sentence.

CHECK: `rows check --partial`, run after the last edit.

| Dictionary | Exit code |
|---|---|
| i8255-device | 0 |
| i8255 | 0 |
| i8255-commands | 0 |
| i8251-device | 0 |
| i8251 | 0 |
| i8251-commands | 0 |

The check outputs are in `corrector/check-<dictionary>.txt`. The six `review-<dictionary>.txt` files in the slice folder are regenerated.

ALSO CHANGED (rows no reader refuted):
- i8255-device rows 6 and 7: the STB branch `if (!state)` is now cited (880-885 and 900-905 for row 6; 880-888 and 900-908 for row 7). The old agrees cited only the stores, so "a low on STB" was not in the lines.
- i8255-commands 0x80..0xFF row 107: OBF is set to one, not cleared, so the sentence was wrong. It is rewritten and its quotes widened to 584-591, 593-596, 612-617 and 629-631.
- i8255 0x00 write row 104 and 0x01 write row 104: the "otherwise nothing is done" negation now cites the whole `write_mode1` body, in two places.
- i8251 0x01 read rows 111 and 112: "returns the status and then clears SYNDET" is now "captures, clears, returns the captured status", which is what the code order does.
- i8251-commands 0x80..0x9F row 108 and 0xA0..0xBF row 106: "every" and "whatever" were dropped from the sentences.
- Structural:
  - New rows: i8255 0x02 read row 9; i8255-commands rows 9 and 10; i8251-commands 0x80..0x9F rows 107 and 108; i8251-commands 0xA0..0xBF row 106.
  - Region widenings: i8251-device header and entry 272-275 become 271-275, and i8251-commands header and entry 804-812 become 804-813.
  - New code regions: i8255-commands 0x00..0x7F gets `set_inte`, `set_inte1` and `set_inte2`; i8251 0x01 write gets a lines-only region at 718.
  - `callees.json` is unchanged.

QUESTIONS:
- In i8255-commands 0x00..0x7F, rows 3 and 5 are still `unfollowed` over the INTE case lines. Those setters are now followed in the same entry, but an `agrees` there would need 8 places and the limit is 6. They are not mine to change, and the reader passed them. Should they be re-judged?
- The tool accepts a `differs` note naming a doc row that is `on: is`. I did not use that for i8251-commands 0x80..0x9F row 108 (it is `extra`, because no official line speaks of a command write clearing SYNDET). Is `extra` the right class there?