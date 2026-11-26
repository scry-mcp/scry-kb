SLICE
mame-sup1-03, lane mame-sup1, dictionary `mc68681` (register file of the MC68681 DUART, MAME only).

WRITTEN
22 of 22, all the lines of `entries.tsv`. Ids are `mc68681:register:<key>:<access>`:
- 0x02 write (CRA)
- 0x03 read (RHRA) and write (THRA)
- 0x04 read (IPCR) and write (ACR)
- 0x05 read (ISR) and write (IMR)
- 0x06 read (CTU) and write (CTUR)
- 0x07 read (CTL) and write (CTLR)
- 0x08 read and write (MR1B/MR2B)
- 0x09 read (SRB) and write (CSRB)
- 0x0A read (1X/16X test) and write (CRB)
- 0x0B read (RHRB) and write (THRB)
- 0x0C read and write (IVR)
- 0x0D read (IP)

They hold 144 rows: 117 `doc` and 27 `mame`. The `mame` rows are 16 `differs`, 10 `extra` and 1 `absent`.

Of the 77 doc rows that owe a verdict, 60 are `agrees`, 16 `differs` and 1 `absent`. A further 40 rows are `on: is` and owe none.

NOT WRITTEN
None.

CHECK
- `rows check --partial` on `mc68681.json` (27 entries: my 22 plus the 5 of earlier slices): exit 0, open 0, faults 0.
- `rows check` without `--partial`: exit 0, faults 0.
- Order: the edits after the audit were checked in my working copy first, then merged into the live folder. Both checks above were run on the live folder after the merge.

DOCUMENTS
- Found: none.
- Added: none.
- NEEDS-OCR: none. `MC68681.raw.txt` was already in the document table.

OLD ENTRY WRONG
I did not compare the old dictionary line by line. I read none of its sentences. Where my rows say something different from it, the source lines decided. No row of mine was written to match an old one.

QUESTIONS
Nothing I believe the check gets wrong. One thing the reader should know:
- The check lets a `differs` note sit on a doc row marked `state: undetermined`. I used it on CRA rows 22 and 30, where the datasheet says "do not use". Each note says what MAME does with the forbidden value.

CALLEES
Only additions; no existing decision changed, and no conflict printed.
- `open`: read_rx_fifo, write_TX, start_ct, get_ct_rate, baud_updated, get_ct_count.
- `engine`: is_transmit_register_empty, adjust, enable, read_inport.
- `none:libc`: max, from_ticks.
- `none:accessor`: get_tx_rate, as_ticks, remaining.
- calc_baud and isunset were already in the table with the same decision.
- Header `engine` of `mc68681.json` gained: receive_register_reset, transmit_register_reset, is_transmit_register_empty, adjust, enable, read_inport.
- Header `official` gained the line ranges listed in `counts.md`.

Audit (`opt-postwork-auditor`, sonnet, read-only)
- It reported 25 findings. I checked each one by reading the cited lines. I fixed 22 and rejected 3.
- The fixes were of three kinds:
  - Sentences cut back to what their lines say.
  - Missing lines added, for example the cited MR1/MR2 framing decode in MR1B/MR2B write, and the OP3 and half_period lines.
  - Dropped conditions put back, for example `read_inport` unset and `side_effects_disabled`.
- Rejected:
  - Finding 17 ("is stored" is not in the datasheet). The contract's rule for stored bits requires that wording.
  - Finding 13 (the CSRB `agrees` cites only the assignments to `rx_baud_rate`/`tx_baud_rate`). Low severity, and the variable names carry the meaning.
  - Finding 16 for RHRA. I did not add the set-on-arrival lines; I dropped the "receiver-ready is set while characters can be read" clause from the row instead, which removes what the finding objected to.
- I ran no second pass; the cap of two passes is respected.

Files in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup1/mame-sup1-03/`:
- `review-mc68681.txt`
- `counts.md`
- `times.tsv`