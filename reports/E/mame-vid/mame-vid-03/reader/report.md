SLICE mame-vid-03: INVALID. There was nothing to read, so this is not an all-clear.

- Rows read: 0
- Closures read: 0
- Verdicts: ok 0, over 0, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0

The writer wrote none of the 41 entries in `entries.tsv`. I checked three things:
- All four `review-sega315_5313*.txt` files hold only the line `No dictionary written: NEEDS-OCR sega315_5313 https://archive.org/details/sega-genesis-software-manual`.
- `pkg/knowledge_rows` contains only the `sega315_5124` files and `callees.json`. A `find` for `*sega315_5313*` under `pkg` returns nothing.
- `counts.md` says the same: 0 of 41 written, because the Genesis Software Manual scan has no usable text layer.

I did not read the writer's report or its counts for any verdict. The only thing I took from `counts.md` is the reason the dictionaries are missing, and the review files and the directory listing say the same.

Lines that are not `ok`:
- `reader.tsv` holds one line: `INVALID - - unreadable`, saying no dictionary exists and zero rows were examined. It is not a verdict on any entry.
- `times.tsv` is written with the start and end timestamps.

This slice can only be read once someone supplies a readable capture of the Genesis Software Manual and the writer rewrites the four dictionaries (`sega315_5313`, `-regs`, `-commands`, `-device`).