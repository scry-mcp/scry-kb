**SLICE** dx-g9-kbc8042-02

**FIXED** 2

- `kbc8042:register:0xFF` row 102 — row quotes rebuilt: `622-628` (the `0xff` case of `write_p60`, which registers `KEYBOARD_ResetDelay` at line 627) so the timer link is visible, plus `2983-2994` and `2995-3005`, together the whole body of `KEYBOARD_Reset` from its signature to `keyb.scanset=1`. Sentence trimmed from "reports scan-code set 1" to "scan-code set is 1", because the scan-set query under `cb_xlat` returns `0x43`, not 1.
- `kbc8042:register:0xEB` row 2 — added quote `188-199` (signature and head of `KEYBOARD_AUX_Event`, which holds lines 200-212) and quote `225-235` (the three `KEYBOARD_AddBuffer` calls that queue the packet, with the M/R/L bits taken from the button state stored at 200-202).

**KEPT** 0 (no reader line was wrong; both `over` lines were correct)

**CHECK** `kbc8042` rc=0 (`rows check --partial`: TOTAL entries 36, items 910, open 0, faults 0). `review-kbc8042.txt` regenerated in the slice folder with `rows review`, rc=0.

**ALSO CHANGED** none. No row outside the two refuted was edited. Sweeping the slice's other negations, the only remaining one (`kbc8042:register:0xFF` row 101, "nothing waits for the host to accept ACK") already quotes `622-628`, `278-284` and `581-582`, the bodies that show it; there are no `agrees` or `unfollowed` closures in this slice.

**QUESTIONS** none.