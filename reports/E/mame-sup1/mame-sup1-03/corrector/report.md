SLICE: mame-sup1-03 (dictionary `mc68681`, emulator mame)

FIXED: 16 (every non-`ok` line of `reader.tsv`)
- `0x02:write`:
  - Rows 104, 105 and 108 were `extra` and are now `differs` on rows 11, 20 and 21. Each sentence carries its agreeing half, and the `agrees` on those three rows are dropped, since one row cannot hold two classes.
  - Row 106 gained a quote of the `case 0x80: // local loopback mode` line (1499-1507).
  - The `agrees` on row 20 is gone, replaced by the `differs`: the stores only run when CR bit 2 was clear.
- `0x03:write` row 101: quote 1429 (the `tra_complete` header) added.
- `0x0B:write`:
  - Row 3 split. "Clears TxEMT" stays `agrees` on 1843; new row 4 "transmission resumes" is `unfollowed` on 1851 (`transmit_register_setup`), with 1852 closed by `parent` to `0x03:write`.
  - Row 2's `agrees` now cites 1443-1454, the whole test with its else arm.
  - New row 5, `on: is`, carries "after the stop bits", because that trigger lives in the serial engine.
- `0x0A:write` row 4 split. "Identical to CRA" is `unfollowed` on the `write_CR` call (1644). New row 5, "control actions apply to channel B", is `agrees` on six places. I dropped "all" from the sentence, because the 6-place cap cannot cite the break and MR-pointer cases.
- `0x08:write`:
  - Row 1 split: "MR2B accessed when the pointer is at MR2" is `agrees` on the whole if/else 1655-1663, and new row 7, "after a write to MR1B the pointer points to MR2", is `agrees` on 1655-1658.
  - Rows 3 and 4 now say only "bit definitions identical to MR1A/MR2A".
  - New rows 5 and 6 cover "control actions apply to channel B", closed on `update_interrupts` and the stores. "Every" is dropped.
- `0x04:write` row 103: quote `mc68681.h:159` ("Counter/Timer Preset Value") added.
- `0x05:read` rows 8 and 15: the entry gained a region of line 108 (`#define MODE_RX_INT_SELECT_BIT 0x40`), closed `agrees` on both rows. The check refuses a closure outside the regions, so a region was the only way to cite it.
- `0x0C:read` row 2: both `agrees` dropped. 557-558 is a plain register read, not an acknowledge. New note 102 is `differs` on row 2, with `get_irq_vector` 418-423 plus `mc68781.h:221` and the plain read 557-558.

KEPT: 0

CHECK:
- `mc68681`: exit 0 (`rows check --partial` on the whole file, TOTAL entries 27, faults 0).
- Besides `corrections.tsv` and `review-mc68681.txt`, I left `check-full.txt` (the full-dictionary check output), `lib.py`, `show.py` and `dump.py`, plus a pre-edit copy of the dictionary, `mc68681.orig.json`, in `/tmp/corr-sup1-03` (outside the slice folder).
- A diff against that copy shows only the eight edited entries changed, all in this slice.
- `review-mc68681.txt` is regenerated (`rows review`, exit 0).

ALSO CHANGED (rows no reader refuted):
- `0x08:write` row 1 and `0x0B:write` row 2 were rewritten to a narrower sentence.
- `0x0A:write` row 5 and `0x08:write` rows 5 and 6 are new rows whose `agrees` cite only some of the places "all" or "every" would need.
- The sweep of the other `agrees`, `unfollowed` and negations found no other row with the same slips. `0x09:read` row 2 (SRB identical to SRA) has the same shape as the CRB and MR rows, but the reader had judged it `ok` and I left it.

QUESTIONS:
- Adding a one-line `lines` region on a MAME source file (`0x05:read` line 108) makes a `#define` citable. Is that an intended use? If not, the bit position of `MODE_RX_INT_SELECT_BIT` cannot be shown by an `agrees`.
- The 6-place and 12-line caps cannot carry a doc sentence such as "all control actions apply to channel B". I split those rows and narrowed the sentence instead of weakening what the code shows.