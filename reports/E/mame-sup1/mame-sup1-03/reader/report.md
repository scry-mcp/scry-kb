SLICE mame-sup1-03 (dictionary mc68681, emulator mame)

- Entries read: 22, all the ones in `entries.tsv`.
- Rows read: 27 note rows (`extra`, `differs`, `absent`).
- Closures read: 61 `agrees` closures. There were no `unfollowed` closures.
- Verdicts: 72 `ok`, 10 `agrees-no`, 3 `over`, 3 `vs`, 0 `wrong`, 0 `party`, 0 `unfollowed-no`, 0 `unreadable`.
- Output: `reader.tsv` and `times.tsv` are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup1/mame-sup1-03/reader`. `stderr.log` and `stream.jsonl` in that folder are not mine.
- `/tmp/add_reader.sh` is a helper I left behind outside the slice folder.

Lines that are not `ok` (entry id, row, verdict, evidence):

- `mc68681:register:0x02:write`, row 104: `vs`. The extra effects of reset transmitter (TxD high, shift register reset, held character dropped) belong in a `differs` on row 11. Official lines 1732-1733 say "All other registers are unaltered" and speak of what reset transmitter changes.
- `mc68681:register:0x02:write`, row 105: `vs`. "Acts only when CR bit 2 was clear" (1810) and the extra TxEMT (official 1759 says only TxRDY is asserted) depart from row 20. It should be a `differs` on row 20.
- `mc68681:register:0x02:write`, row 106: `over`. Line 1383 shows `(MR2 & 0xc0)==0x80` but not that this is local loopback (true around: mc68681.cpp:1769-1771).
- `mc68681:register:0x02:write`, row 108: `vs`. Official 1761-1763 speak of a character at transmitter disable. MAME dropping a held character (1823) should be a `differs` on row 21.
- `mc68681:register:0x02:write`, agrees with row 20: `agrees-no`. The stores at 1812, 1814 and 1816 run only under `if (!BIT(CR,2) && BIT(data,2))` (1810). A second enable does none of it, and it also sets TxEMT.
- `mc68681:register:0x03:write`, row 101: `over`. The name `tra_complete` is not in any quoted line (true around: mc68681.cpp:1429-1441).
- `mc68681:register:0x0B:write`, agrees with row 3: `agrees-no`. Line 1843 clears TxEMT, but "transmission resumes" rests on `transmit_register_setup`, an engine callee whose body is not cited.
- `mc68681:register:0x0B:write`, agrees with row 2: `agrees-no`. Lines 1451-1455 are only the else arm. The trigger (`tra_complete`, 1429-1441) and the "no character waits" test (1443) are not cited.
- `mc68681:register:0x0A:write`, agrees with row 4: `agrees-no`. Only the channel-B arms (`write_b_tx`, ISR `_B` bits) are cited. "Every control action" (SR, `rx_enabled`, FIFO, `m_tx_*`) is not.
- `mc68681:register:0x08:write`, agrees with row 1: `agrees-no`. Lines 1655-1658 show only the MR1 arm setting `MR_ptr=1`. The MR2 arm (1660-1663) is not cited for this row.
- `mc68681:register:0x08:write`, agrees with row 3: `agrees-no`. For an `[every]` row it cites only `MR1=data` and the parity switch, cut at 1682.
- `mc68681:register:0x08:write`, agrees with row 4: `agrees-no`. For an `[every]` row it cites only `MR2=data` and the stop-bit switch 1699-1713.
- `mc68681:register:0x04:write`, row 103: `over`. "The preload" is not in the lines, which show only `CTR.w.l` (true around: mc68681.h:159 and mc68681.cpp:282).
- `mc68681:register:0x05:read`, agrees with row 8: `agrees-no`. Line 1529 tests `MR1 & MODE_RX_INT_SELECT_BIT`, so the bit position (MR1B[6]) is not in the lines (true around: mc68681.cpp:108, 0x40).
- `mc68681:register:0x05:read`, agrees with row 15: `agrees-no`. Same lines 1529-1550, same missing bit position (MR1A[6]) (true around: mc68681.cpp:108).
- `mc68681:register:0x0C:read`, agrees with row 2: `agrees-no`. Lines 557-558 are a plain read of register 0x0C, not an acknowledge cycle. Line 423 `return IVR` does not show it is the acknowledge path (true around: mc68681.cpp:417-423, `get_irq_vector`).