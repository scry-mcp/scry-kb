**SLICE** mame-sup2-01 (upd1990a-device, upd1990a, upd1990a-commands). All 12 open `state` items are closed. The `check --partial` run for each dictionary now ends at exit 0 with 0 faults. Before the edit, device and registers ended at 1 (5 and 7 open) and commands at 0. `review-<dictionary>.txt` is regenerated in the slice folder (exit 0, no stderr).

| Dictionary | Closed by a new row | Closed by a note | Closed by a closure | Exit |
|---|---|---|---|---|
| upd1990a-device | 0 | 1 | 4 | 0 |
| upd1990a | 0 | 0 | 7 | 0 |
| upd1990a-commands | 0 | 0 | 0 | 0 |

Details, with line numbers in `upd1990a.cpp`:
- **Device, note (row 29, `extra`):** the `m_testmode` write at line 353, in `stb_w`. The note is "MAME sets its test-mode flag when the command read at a strobe is the test command", quoting lines 344 and 353. The document's rows say nothing about entering test mode, so it is `extra`, like the existing row 28.
- **Device, closures:** the `m_data_out` writes in `data_out_tick` (line 146), `stb_w` (lines 237 and 253) and `clk_w` (line 407), and the `m_oe` write in `oe_w` (line 433). Each is closed with `parent`, naming the entry whose row or verdict already covers that line:
  - 146: command 0x03, row 6
  - 237: command 0x01, verdict on row 2
  - 253: command 0x02, verdict on row 4
  - 407: register 0x03, verdict on row 8
  - 433: register 0x00, row 3
- **Register 0x02 (`stb_w`), closures:** `m_c_unlatched` writes in `device_start` (line 88), closed on the device entry's reset row 24. The `c0_w`, `c1_w` and `c2_w` writes (lines 442, 448, 454) are closed on registers 0x04, 0x05 and 0x06.
- **Register 0x09 (`tp_r`), closures:** `m_tp` writes in `device_start` (line 87, device row 24), `tp_tick` (line 140, command 0x07 row 5) and `stb_w` (line 278, command 0x02 verdict on row 11).

No existing row was changed.

**QUESTIONS**
- I used `parent` instead of `unseen` for the 11 closures, and I would like confirmation that this is right. Every one of those writes is something another entry already states or judges, and `parent` makes the tool check that the owner really has a row or verdict on that line. `unseen` would only carry my own sentence. If you meant `unseen` for those, the owners are in `apply.py` in the fixup folder.
- `chip:device:upd1990a` line 146 (`m_data_out` in `data_out_tick`) is closed under command 0x03, but `tp_tick` and `data_out_tick` serve every TP and DATA OUT command. The tool forces one owner per line, so the toggle is attributed to the single row that happens to quote it. I do not think the tool should owe it to the device entry at all.
- The device entry's row 22 quotes line 490, which also says "DATA OUT 1 Hz" for Register Hold, but its sentence covers only the test-mode release. That is an earlier writer's row, so I left it alone, but the 1 Hz fact has no sentence in the device entry.