**SLICE**
mame-snd3-04, dictionary `ym2610`, emulator mame.

**WRITTEN**
22 of 22: 0x0D, 0x0E..0x0F, 0x10, 0x11, 0x12..0x13, 0x14..0x15, 0x16..0x17, 0x18, 0x19..0x1A, 0x1B, 0x1C, 0x21, 0x22, 0x24, 0x25, 0x26, 0x27, 0x28, 0x30..0x3F, 0x40..0x4F, 0x50..0x5F, 0x60..0x6F. All are `ym2610:register:<key>`.
- 0x0E..0x0F is `source: emulator` with `searched` filled.
- Rows: 70 `doc` (47 write, 23 is) and 12 `mame` (7 differs, 4 extra, 1 place).
- Verdicts on the 47 `doc` rows that owe one: 41 agrees, 6 differs.

**NOT WRITTEN**
None.

**CHECK**
- `ym2610`, `rows check --partial`: exit 0 (28 entries including slice 03's six, 561 items, 0 open, 0 faults).
- `ym2610`, `rows check` without `--partial`: exit 0.
- The `official` header now declares 241 lines, all owned by an entry.

**DOCUMENTS**
- Found: none new. The YM2610 manual in the table, added by slice 03, was enough.
- Added: none.
- NEEDS-OCR: none.
- bitsavers: https://bitsavers.org/components/yamaha/ answered HTTP 403 to this session's fetch, so its listing was not read. `searched` for 0x0E..0x0F says so.
- Official lines I left out of the declared ranges, which a later slice may widen:
  - 740-741, the $29 to $2F cells drawn as = signs.
  - 552-591, the ADPCM initial-values table, whose lines mix the ADPCM-A and ADPCM-B columns.
  - 1126-1178, the ADPCM-B synthesis procedure table.
  - 1263-1297, the Status 0 and Status 1 read description.

**OLD ENTRY WRONG**
- The manual draws the FM registers of detune/multiple, total level, key scale/attack and decay/AMON as $31 to $3E, $41 to $4E, $51 to $5E and $61 to $6E. The old keys are 0x30..0x3F, 0x40..0x4F, 0x50..0x5F and 0x60..0x6F. I kept the listed keys, and the `doc` rows say the manual's own range.
- The manual's ADPCM-B table leaves $16, $17 and $18 unlabeled (drawn as = signs). The old dictionary calls them "prescale" and "data write". I kept those names, and the rows say the manual gives no label. MAME's `differs` notes on those rows give its prescale and CPU-data reading.
- The manual's sampling-rate formula divides delta-N by 256, with a translator's note about 216. MAME's position accumulator carries at 0x10000, so its divisor is 65536. This is a `differs` row on 0x19..0x1A.

**QUESTIONS**
- No check rule blocks a row. Two tensions to know about:
  - A manual row whose sentence says what a bit is for (AMON in 0x60..0x6F, MSK in 0x1C) is closed on MAME's store, because the manual's wording cannot say "stored". The rule asking the sentence to say "stored" fits notes, not `doc` rows.
  - The same-entry `extra` rule is judged by reading. For the bits the manual draws as "-" in $10 I used `differs` rather than `extra`, since MAME forces D5 and D6 there.
- The auditor (`opt-postwork-auditor`, sonnet) reported 8 findings, all of type A (a sentence saying more than its lines). I verified each by reading and fixed all 8 (details in `counts.md`).

**CALLEES**
None added or changed. `callees.json` is byte-identical to its state at the start.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd3/mame-snd3-04/`: `review-ym2610.txt`, `counts.md`, `times.tsv` and `check-ym2610.txt`.