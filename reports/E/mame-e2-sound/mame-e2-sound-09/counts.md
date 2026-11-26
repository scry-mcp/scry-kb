# es5505, slice mame-e2-sound-09

## Entries

Written: 6 entries, covering the 45 listed keys through `merged.tsv`.

| Entry key | Name | Doc rows | MAME rows | Regions | Closures |
|---|---|---|---|---|---|
| 0x00..0x01 | control and frequency | 28 | 3 | 11 | 10 |
| 0x02..0x03 | loop start, pole 3, CH1 | 10 | 1 | 9 | 8 |
| 0x04..0x05 | loop end, pole 2, CH2 | 11 | 1 | 9 | 10 |
| 0x06..0x07 | cutoff, pole 1, CH3 | 9 | 1 | 9 | 8 |
| 0x08..0x0C | volume, mode, pot | 18 | 4 | 25 | 10 |
| 0x0D..0x0F | voices, IRQ, page | 10 | 2 | 15 | 21 |

Not written: none. The listed keys were not written one by one because the document
addresses sixteen register addresses whose meaning the page register selects; a listed key
such as `low:0x00` is not a canonical `register` key, and the three blocks collide on the
same address, so the entries are ranged keys over the address space and `merged.tsv` maps
each listed key to its covering entry.

## Rows and verdicts

- Rows: 98, of which 86 `doc` and 12 `mame`.
- Verdicts and notes: 35 `agrees` closures, 5 `absent` notes, 6 `extra` notes, 1 `differs` note.
- Other closures: 21 `decode`, 6 `structure`, 3 `layout`, 2 `build`.

## Callees added to `pkg/knowledge_rows/callees.json`

- `mame:m_sample_rate_changed_cb` = `engine`
- `mame:update_internal_irq_state` = `engine`
- `mame:update_irq_state` = `engine`
- `mame:m_irq_cb` = `engine`
- `mame:get_address_acc_shifted_val` = `none:accessor`
- `mame:get_address_acc_res` = `none:accessor`
- `mame:get_integer_addr` = `none:accessor`

No decision already in the table was changed.

## Documents

- Found and used: `ES5505.raw.txt`, the Ensoniq ES5505 (OTIS) specification, class
  `maker-datasheet`, text `ocr` (pdftotext 26.10.0). It was already in the lane's document
  table and in `~/.local/state/scry/documents/` when this slice started; nothing was
  downloaded or captured here.
- Missing: none.
- Official ranges declared: 120-143, 144-259, 260-288, 289-339. All 220 non-blank lines are
  held by an entry; none is closed at dictionary level and none is unowned.

## Checks

- `rows check` (without `--partial`): exit 0. `rows check --partial`: exit 0.
- `slice_complete.py`: "all entries written".
- Read-only audit (`opt-postwork-auditor`, sonnet): 13 findings, all verified by reading;
  12 stood and were fixed, 1 (row 104 of 0x0D..0x0F) had already been fixed before the audit
  text was rendered.
