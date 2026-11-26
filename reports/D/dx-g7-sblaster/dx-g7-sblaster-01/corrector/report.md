SLICE: dx-g7-sblaster-01 (sblaster), dictionary `sblaster`.

FIXED: 17 (every line of `reader.tsv` not `ok`).

- 0x02 `agrees dosbox-x 2`: refuted. `SETPROVOL` takes a 4-bit field per channel, so the `agrees` became a `differs` note on row 2 quoting 2770-2772 and the macro at 401-403.
- 0x04 `agrees dosbox-x 3`: trimmed to 3317-3318; an `extra` note quotes 3319-3321 for the ESS identification-string reset.
- 0x08 `agrees dosbox-x 2`: same 4-bit departure, became a `differs` note on row 2 quoting 2784-2786 and 401-403.
- 0x0A `agrees dosbox-x 3`: kept 3220-3221 and 1351-1359; an `extra` note quoting 1352-1359 states the repeat of the last value when the buffer is empty.
- 0x0C row 2: quote widened with 634-635 and 638-639; the two `see-also` closures over those lines removed.
- 0x0E row 3: quote widened with 640-645, which names 2xEh as the read-only Read-Buffer Status port.
- 0x0E `closed unseen 3234-3237`: reason false. Replaced by an `extra` note quoting 3234-3237, since the DESERT/JUNGLE hack raises `dsp.out.used` and bit 7 of this port is program-visible.
- 0x22 row 4: quote widened with 2765-2766, the case that sends a write of register 0x00 to `CTMIXER_Reset`.
- 0x22 `agrees dosbox-x 2`: refuted, became a `differs` note on row 2 quoting 2822-2824 and 401-403.
- 0x26 row 2, 0x2E row 2, 0x32..0x33 row 2, 0x34..0x35 row 2, 0x38 row 2: sentences trimmed to what the register line says. The sequence line 1566 is owned by entry 0x05, so no wider quote exists inside these entries' regions.
- 0x28 `agrees dosbox-x 2`: refuted, became a `differs` note on row 2 quoting 2830-2832 and 401-403.
- 0x2E row 3 and 0x38 row 3: the false `differs` rows removed. Their lines are now `agrees` closures on row 2 (2834-2836 and 3038-3039; 2899-2902 and 3078), which is what row 2 says a write does.

KEPT: 0.

CHECK: sblaster, `rows check --partial` exit 0 (23 entries, 449 items, 0 open, 0 faults). Full `rows check` also exit 0. The slice's `review-sblaster.txt` was regenerated.

ALSO CHANGED: two closures no reader line refuted, both forced by the refuted verdicts. The read `agrees` closures of 0x22 (3018-3019) and 0x28 (3036-3037) became `structure`, because a row holds one verdict class and those rows now carry a `differs` note. 0x04's `agrees` was trimmed to 3317-3318 as the reader allowed, beside the new `extra` note.

QUESTIONS: the one-line, one-region rule leaves a true statement unwritable. For 0x26, 0x2E, 0x32..0x33, 0x34..0x35 and 0x38 the document's description of the write is the shared sequence line 1566, owned by entry 0x05. A doc row may not quote a line outside its own region, and adding the line to the region while closing it `elsewhere` is refused ("claimed by row 2 and closed as elsewhere: one of the two"). Their write rows therefore say only "is written with the left and right ... fields" instead of "a write sets the fields". If a doc row could cite a line another entry owns, as an emulator verdict may cite another entry's `open` callee, those five rows would carry the stronger sentence.