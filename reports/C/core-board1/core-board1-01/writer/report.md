SLICE
core-board1-01 (lane core-board1): pit8253-device, pit8253, pic8259-device, pic8259, pic8259-commands. Emulators: dosbox-x and mame.

WRITTEN
20 dictionary entries cover all 22 ids. The earlier pilot had already merged `pit8253:register:0x00`, `0x01` and `0x02` into one range entry, `0x00..0x02`. All other entries were brought to the rules; I wrote one new one.
- pit8253-device: `chip:device:pit8253`
- pit8253: `0x00..0x02`, `0x03`
- pic8259-device: `chip:device:pic8259`
- pic8259: `0x00` read, `0x00` write, `0x01` read, `0x01` write
- pic8259-commands: 12 entries (the last four have no "agrees" verdicts)
  - `0x00..0x07`, `0x08..0x0F`, `0x10..0x1F`, `0x20..0x27`
  - `0x40..0x47` (new, written by me)
  - `0x48..0x4F`, `0x60..0x67`, `0x68..0x6F`, `0x80..0x87`, `0xA0..0xA7`, `0xC0..0xC7`, `0xE0..0xE7`

NOT WRITTEN
None.

CHECK
I ran `rows check --partial` and `rows check` (without the flag) on each dictionary. All ten runs exit 0 with 0 faults and 0 open items:
- pit8253-device
- pit8253
- pic8259-device
- pic8259
- pic8259-commands

DOCUMENTS
Found: none new. The 8254 and 8259A captures were already in the table.
Added: none.
NEEDS-OCR: none.
The new entry `0x40..0x47` is `source: emulator` with `searched` filled. The 8259A capture shows the OCW2 chart only as a figure image, so no text line names the no-operation form. A web search found an Intel 386 manual that lists 010 as no operation, but that is another product.

OLD ENTRY WRONG
Where the quoted lines disagree with the old dictionary or the pilot's rows:
- pit8253 `0x03`, dosbox-x row 214: the old text said a read of any counter returns the status another counter latched. The code (timer.cpp 764-768) clears the other counters' latch flags and latches the status of the counter being read. I corrected the sentence.
- pit8253 `0x03`, mame row 102: "only the control word sets null count" was drawn from a truncated body. I now cite `load_count` whole.
- pit8253-device, row 31: the datasheet result (status latched for counter 2 but not counter 1) had been dropped. Restored.
- pit8253-device, mame row 39: an `agrees` that "GATE is always sampled on the rising edge of CLK" was contradicted by `gate_w_deferred` (pit8253.cpp 1128-1133), which applies GATE at once when a clock frequency is set. It is now a `differs` note.
- pic8259 `0x00` read, mame row 6: MAME picks a poll read by the P bit alone (pic8259.cpp 191). Changed from `agrees` to a `differs` note.
- pic8259-device, row 38: the datasheet hedge "unless it comes during a normal IR7 routine" had been dropped. Restored.

The fixes above came from a single audit pass. The cap of two passes was respected, and the audit findings I verified were fixed or listed as open below.

Fixes applied:
- Doc rows that are advice to the programmer became `on: is` with their verdicts removed (pit8253 rows 9 and 10, and in the 0x03 entry rows 4, 11 and 16; pit8253-device rows 5 and 26; pic8259-device row 45; pic8259-commands `0x20..0x27` row 5).
- Doc rows with two halves were split: pit8253 rows 5, 12 and 23; pic8259-device row 12; pic8259-commands `0x08..0x0F` row 3 and `0x20..0x27` row 4.
- Over-claiming sentences in notes were reworded to what their quoted lines show, mainly the "not stored", "no default IR7" and ICW1 "stores nothing" negations.

Findings I did not fix (the closing audit pass was one only):
- **pit8253-device, `agrees` on decode-only lines:**
  - dosbox-x rows 22, 33, 38, 43 and 29.
  - mame rows 8, 30 and 7.
  - dosbox-x row 8 (the OUT half).
  - mame row 25 (cites only the half-cycle reload).
  - dosbox-x note 206 (the restart-at-once claim holds only for the branch it cites).
  - I did not re-run an audit after the fixes, so these are the findings from the single pass.
- **pit8253 `0x03`:** mame row 34 cites only the status latch flag (pit8253.cpp 936). The read side lives in the `0x00..0x02` entry, and the check refuses a verdict that cites lines outside its own entry's regions.
- **pic8259-device:** mame row 13 and rows 34, 39 and 46 on either emulator may be partial.
- **pic8259, ICW3 and ICW4:** ICW3 `agrees` on `m_slave = data` (row 6) is a store whose purpose is the document's.
- **pic8259-commands `0x08..0x0F`:** the read half of the poll behaviour lives in the `0x00` read entry as extra notes, because the check refuses a verdict that cites lines outside the entry.

QUESTIONS
1. The check refuses an `agrees` that cites lines outside the entry's own regions. Entries that share a handler (pit8253 `0x03` and `0x00..0x02` share the read function; pic8259 OCW3 poll and the `0x00` read share `pic8259_device::read`) cannot give the other half of a two-half row its verdict. I recorded those halves as `extra` notes in the entry that owns the read path. A cross-entry verdict would be cleaner but would be a new mechanism, which I did not build.
2. The check does not accept a `differs` or `agrees` on a row with `on: is` in this form. Several doc rows that mix description and advice had to be split by hand into a describing row and an `is` row (the pit8253 row 12 and pic8259-device row 12 splits above).
3. A `parent` closure over lines of an entry's own function required the owner to hold them by a row or a non-owned closure. Four pilot closures were circular or pointed at an owner with no row (pit8253 mame 1044-1048 and 1059-1063, pic8259 ICW1 252-253, pic8259 polling 198-211). I replaced them with `extra` notes or `structure` closures rather than inventing rows.

CALLEES
No decision added or changed in `callees.json`.

Files are in the slice folder: `review-<dictionary>.txt` for each of the five dictionaries, `counts.md`, `times.tsv`. The dictionaries are in `/Users/marcos/.local/state/scry/kb-groups/lanes/core-board1/pkg/knowledge_rows/chips`.