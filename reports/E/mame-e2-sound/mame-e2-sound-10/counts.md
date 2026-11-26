# es5506, slice mame-e2-sound-10

## Entries

Written: 10 entries, covering the 48 listed keys through `merged.tsv`.

| Entry key | Name | Doc rows | MAME notes | Regions | Closures |
|---|---|---|---|---|---|
| 0x78 | page register | 4 | 2 | 7 | 13 |
| 0x70 | voice interrupt vector | 3 | 4 | 7 | 7 |
| 0x68 | pot a/d | 3 | 2 | 7 | 8 |
| 0x00..0x0F | control, start, fc, ch0 | 24 | 3 | 7 | 13 |
| 0x10..0x1F | end, accum, volume, ch1 | 13 | 4 | 7 | 8 |
| 0x20..0x2F | rvol, ramps, poles, ch2 | 11 | 3 | 7 | 8 |
| 0x30..0x3F | ecount, k2, poles, ch3 | 14 | 2 | 7 | 8 |
| 0x40..0x4F | k2ramp, k1, poles, ch4 | 11 | 2 | 7 | 8 |
| 0x50..0x5F | actv, wclk, k1ramp, ch5 | 13 | 2 | 7 | 9 |
| 0x60 | mode, lrend, empty | 11 | 1 | 4 | 6 |

Not written: none. The listed keys were not written one by one because a listed key such as
`low:0x00/8` is not a canonical `register` key: the same address carries a different register in
each page block (low, high and test), so the three blocks collide on one address. The entries are
keys over the address space and `merged.tsv` maps each listed key to its covering entry.

## Rows and verdicts

- Rows: 131, of which 106 `doc` and 25 `mame`.
- Notes by class: 3 `differs`, 12 `absent`, 10 `extra`.
- Verdict closures: 24 `agrees`; other closures: 39 `decode`, 19 `layout`, 6 `see-also`,
  1 `electrical`, 3 `parent`.
- Quotes: 151. Official lines declared: 387, of which 385 held by an entry's region and 2 closed
  at dictionary level; none unowned.

## Callees added to `pkg/knowledge_rows/callees.json`

- `mame:m_read_port_cb` = `none:accessor`
- `mame:util::sext` = `none:accessor`

No decision already in the table was changed.

## Documents

- Found and added: `ES5506.raw.txt`, the Ensoniq OTTO Specification Rev 2.3 (ES5506), class
  `maker-datasheet`, text `ocr`, kept with its PDF from
  https://archive.org/details/es5506_copy (`es5506_copy_text.pdf` carries archive.org's OCR
  text layer; `pdftotext -raw` 26.10.0 made the capture).
- Missing: none. The capture is OCR of a scan and garbles some digits and symbols; rows that
  depend on a doubtful glyph either omit the digit or say the scan is doubtful.
