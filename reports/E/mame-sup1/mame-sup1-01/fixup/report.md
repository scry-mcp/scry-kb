SLICE: mame-sup1-01. Everything is additive: 0 lines removed, 48 added in `i8255.json` and 154 in `i8251.json`. `rows check --partial` ends at exit 0 for all six dictionaries, and `review-<dictionary>.txt` is regenerated in the slice folder for all six. The earlier checks had exit 1 with 14 open items in `i8255` and 18 in `i8251`; all 32 are now closed.

| Dictionary | By a new row | By a note | By a closure | Exit |
|---|---|---|---|---|
| i8255-device | 0 | 0 | 0 | 0 |
| i8255 | 0 | 0 | 14 | 0 |
| i8255-commands | 0 | 0 | 0 | 0 |
| i8251-device | 0 | 0 | 0 | 0 |
| i8251 | 0 | 4 | 14 | 0 |
| i8251-commands | 0 | 0 | 0 | 0 |

- **i8255 (14 closures):** every item is a `parent` closure naming the entry whose rows already hold those lines. The owners are the mode set (`i8255:command:0x80..0xFF`), the bit set/reset (`i8255:command:0x00..0x7F`) and the port C write (`i8255:register:0x02:write`).
- **i8251 closures (14):**
  - Three `unseen` closures cover the `device_start` zero-fills of `m_rx_data`, `m_command` and `m_status`; `device_reset` sets them again.
  - The other 11 are `parent` closures. The owners are `chip:device:i8251`, `i8251:register:0x01:read` (where `receive_character` writes `m_rx_data`), `i8251:register:0x00:read`, `i8251:register:0x00:write` and `i8251:command:0x00..0x1F`.
- **i8251 notes (4, all `extra`):**
  - Row 105 in `i8251:register:0x00:write` covers `write_cts`, which stores the CTS level and rechecks the transmit start.
  - Rows 113, 114 and 115 in `i8251:register:0x01:read` cover three status writers:
    - `receive_clock` sets PE and FE.
    - `sync1_rxc` and `sync2_rxc` set PE under their parity rule.
    - `transmit_clock` sets TxEMPTY.

QUESTIONS:
1. `i8251:register:0x01:read` rows 113 and 114 are `extra` only because the datasheet lines for PE and FE (947-952, 962-968) are outside the entry's declared official ranges. A `doc` row for each flag would make these two notes `differs` or `agrees` instead. I did not add it, because the brief says to change no row for any other reason.
2. `i8251:register:0x00:write` row 105 (`write_cts`, line 879) is `extra` because the entry's official region does not mention CTS. Row 4 of `chip:device:i8251` does, but it is an `is` row, so it owes no verdict. If the tool means `extra` to hold only when no line of the whole dictionary speaks of the subject, this note needs another home.

The `parent` closures rely on the tool accepting an owner whose rows are `extra` notes or `agrees` closures; it did. I did not verify the `unseen` reason's claim that `device_reset` follows `device_start` at machine start beyond lines 524-531. `apply.py` in the fixup folder is the one-off script that made the edits.