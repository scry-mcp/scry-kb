SLICE
dx-g7-sblaster-02, dictionary `sblaster`: the seven mixer registers 0x39, 0x3A, 0x3E, 0x40, 0x80, 0x81 and 0x82.

FIXED
5 (every line of `reader.tsv` not `ok`).

- 0x39 row 2 (`over`): sentence trimmed to "Register 0x39 is written with the right line-in volume field." Line 1821 only names the register, and the sequence line 1566 that would carry "a write sets it" belongs to entry 0x05, so no wider quote exists inside this entry's region. The `agrees` at 2909-2911 stays (it stores `val>>3` in `mixer.lin[1]`).
- 0x3A row 2 (`over`): same, "Register 0x3A is written with the mic volume field." The `agrees` at 2912-2914 stays.
- 0x40 row 6 (`over`): quote widened from 3113-3114 to 3094 plus 3110-3115, so both conditions the sentence rests on are cited (no ESS chip, and not an SB16); the text is unchanged.
- 0x80 row 2 (`over`): "Bits D3 to D0" dropped, since the capture keeps the four IRQ labels but not their columns. Now "The byte from register 80h carries four interrupt fields, IRQ10, IRQ7, IRQ5 and IRQ2, and setting the corresponding bit to 1 selects the IRQ." The `agrees` at 2933-2938 still shows the four bits as IRQ2, IRQ5, IRQ7 and IRQ10.
- 0x81 row 2 (`over`): bit positions dropped the same way. Now "The byte from register 81h carries six DMA fields, DMA7, DMA6, DMA5, DMA3, DMA1 and DMA0." The `agrees` at 2989-2996 still shows the six channels.

The second sweep over the slice's other `agrees`, negations and conditions found nothing to change: every other verdict and note of the seven entries quotes the condition it rests on (0x39/0x3A row 3, 0x3E row 5, 0x82 row 4), and the two PC-98 branch verdicts (0x80 row 3, 0x81 row 3) are paired with their PC-98 notes.

KEPT
0.

CHECK
`sblaster`: `rows check --partial` exit 0 (31 entries, 704 items, 0 open, 0 faults). The full `rows check` also exits 0. `review-sblaster.txt` was regenerated after the last edit.

ALSO CHANGED
None. Only the five refuted rows and the quotes and digests they needed were touched; no callee decision changed.

QUESTIONS
The one-line, one-region rule leaves a true statement unwritable, the same limit slice 01 recorded for 0x26, 0x2E, 0x32..0x33, 0x34..0x35 and 0x38. The document states that a mixer register is set by writing its value through the data port at line 1566, owned by entry 0x05; a `doc` row may not quote a line outside its own region, and closing it `elsewhere` is refused. So 0x39 row 2 and 0x3A row 2 say "is written with the ... field" instead of "a write sets the field". If a `doc` row could cite a line another entry owns, as an emulator verdict may cite another entry's `open` callee, both rows would carry the stronger sentence.