SLICE: core-board2-01 (lane core-board2). The reader marked 75 lines not `ok`.

FIXED: 73. `corrections.tsv` gives each fix.

KEPT: 2. The reader is right on both, but the check cannot take the fix:
- `ins8250:register:0x03`, `agrees mame 3`. The read case `data = m_regs.lcr;` (ins8250.cpp:474) is a local assignment with no listed item. A place over it fails with "closes no listed item", so only `return data;` at 506 can be cited.
- `ins8250:register:0x04`, `agrees mame 11`. Same for `data = m_regs.mcr;` (477).

CHECK (`rows check --partial`):
- ins8250-device: exit 0.
- ins8250: exit 0.
- mc146818-device: exit 0.
- mc146818: exit 0.

The full check without `--partial` passes for the other three. It fails for mc146818 only on closures that name `mc146818:register:0x0C`, which this slice does not hold. I did not touch `callees.json`.

`corrections.tsv` and the four `review-<dictionary>.txt` files are regenerated in the slice folder.

ALSO CHANGED: all of these follow from a reader complaint; no row the reader passed was edited on its own.
- **ins8250-device:** row 12 is split. A new row 15 (`is`) carries Note 2, "bits 7-4 driven by the inputs". Its emulator proof is in `update_msr`, which the 0x06 entry holds.
- **ins8250-device:** `update_interrupt` is added as a region of the entry, with its pending branch closed `unseen`/`structure`. `m_out_int_cb` is added to the header `engine` list so INTR going low can be cited.
- **ins8250 0x00:** the idle-branch half of note 101 becomes a new differs note 103.
- **ins8250 0x02:** dosbox row 7 changes from `agrees` to a new differs note 204, since the interrupt clear depends on the FIFO threshold.
- **ins8250 0x03:** new differs note 101 for the break in loopback. It replaces the `agrees` on row 10.
- **ins8250 0x04:**
  - The `unfollowed` closure on mame 366 is removed, because mame row 10 is now a differs.
  - Dosbox rows 3 and 5 become `unfollowed` on the driving calls.
  - Dosbox row 6 gets differs note 204.
  - Dosbox row 7 uses the old note 203 as its differs.
  - New absent note 205 on row 9.
- **ins8250 0x05:** dosbox rows 6, 7 and 8 become differs notes 208 to 210. The old extra note 206 merges into 209.
- **ins8250 0x06:** dosbox rows 6 and 9 to 12 become differs notes 202 to 206.
- **mc146818-device:** a new extra note 101 for the square-wave output driven low on reset.
- **mc146818 0x0B:**
  - Rows 7 and 14 are split. New `is` rows 21 and 22 carry the RS3-RS0 rate.
  - Row 102 stays a differs; it cites the one-hour increment at 163-170 beside the header TODO.

QUESTIONS:
- Is there a way for an `agrees` to cite a local assignment that has no listed item, such as `data = m_regs.lcr;`? The 12-line limit stops one place from spanning the 474-506 gap, so rows 0x03 mame 3 and 0x04 mame 11 keep the weak `return data;` place.
- An `absent` note over a body longer than 72 lines cannot be written, so mame `time_tick` cannot be cited for the DSE row (`mc146818:register:0x0B`, row 102). I kept it as `differs` with the observable hour increment. Should such a case be allowed another form?