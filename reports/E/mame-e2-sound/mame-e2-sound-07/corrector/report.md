SLICE mame-e2-sound-07

**FIXED 13** (all rows the reader marked `over`; each fix widened the quote at the point the reader named, no sentence was weakened)

- `0x00..0x02` row 1: +38, 133, 123 (header names pitch; `base1` is the channel block; the per-sample loop)
- `0x00..0x02` row 2: +348, 109, 123 (`m_stream->update()` before the store; the stream update and its loop)
- `0x08..0x0A` row 1: +134, 51 (`base2 = m_regs+0x200+0x2*ch`; `01: loop (b0)`)
- `0x200` row 1: +49-50, 134 (header `00: type (b2-3), reverse (b5)`; `base2` at 0x200)
- `0x200` row 2: +137, 200 (`delta` is the pitch; `cur_pos += pdelta`)
- `0x200` row 4: +174, 195 (the two masks are where the stored byte is read)
- `0x201` row 1: +134, 51 (`base2[1]` is 0x201; bit 0 is loop)
- `0x13F` row 1: +146, 527-528 (0x88 middle is index 7 = 0x18-0x11; the pan table)
- `0x214` row 2: +97-101 (`keyon` stores the bit in `m_regs[0x22c]`)
- `0x22D` rows 1, 2, 3 and `0x22E` row 1: +63, 118-129 (`80 = Reverb RAM`; `m_ram` is the reverb buffer)

**KEPT 0**

**CHECK** k054539 `--partial`: exit 0 (`TOTAL entries 17, items 127, open 0, faults 0`)

**ALSO CHANGED** none. No `agrees` or `unfollowed` closures exist in this dictionary; I re-read every negation-limited sentence (`0x0C..0x0E` rows 2-3, `0x200` row 3, `0x22E` row 2, `0x22F` rows 1-2, `0x22C` row 1) and each is carried by its quoted condition and body, so no other row was touched. Only entries listed in `entries.tsv` were edited; `callees.json` needed no change.

`corrections.tsv` is in `corrector/`, and `review-k054539.txt` in the slice folder was regenerated.

**QUESTIONS** none.