SLICE mame-vid-02: **INVALID, nothing to read.**

- Rows read: 0. Closures read: 0.
- Verdicts: `ok` 0, `over` 0, `wrong` 0, `vs` 0, `party` 0, `agrees-no` 0, `unfollowed-no` 0, `unreadable` 0.

Lines that are not `ok`:
- The 22 entries in `entries.tsv` (1 in `sega315_5313-device`, 9 in `sega315_5313`, 12 in `sega315_5313-regs`) point at three dictionaries that do not exist. `pkg/knowledge_rows` holds only `callees.json` and the `sega315_5124*` files.
- All three `review-*.txt` files say `No dictionary written: NEEDS-OCR sega315_5313 https://archive.org/details/sega-genesis-software-manual`. `check-after-writer.txt` and `counts.md` also record 0 of 22 entries written.
- `reader.tsv` holds a single INVALID line, written so the zero cannot read as a clean pass.
- I could not recover the real start time of `times.tsv`: I overwrote it when I read the slice's own `times.tsv` by mistake. The start I wrote is the writer's end time, so it is approximate. The end time is correct.

I changed nothing outside `reader/`.