# Slice mame-sup1-01

Entries written: 22 of 22 (none left out). Dictionaries: i8255-device 1, i8255 8, i8255-commands 2, i8251-device 1, i8251 4, i8251-commands 6.
Parties: doc rows and MAME notes; DOSBox-X is not declared for these dictionaries.

## Per dictionary
- i8255-device: doc rows 13, doc rows on is 6, entries 1, mame notes 5, note differs 3, note extra 2, verdict agrees 3, verdict differs 3, verdict unfollowed 1
- i8255: doc rows 24, doc rows on is 11, entries 8, mame notes 7, note differs 1, note extra 6, verdict agrees 11, verdict differs 1, verdict unfollowed 1
- i8255-commands: doc rows 14, doc rows on is 4, entries 2, mame notes 2, note differs 2, verdict agrees 2, verdict differs 2, verdict unfollowed 6
- i8251-device: doc rows 18, doc rows on is 8, entries 1, mame notes 6, note differs 1, note extra 5, verdict agrees 9, verdict differs 1
- i8251: doc rows 31, doc rows on is 14, entries 4, mame notes 3, note absent 1, note extra 2, verdict absent 1, verdict agrees 11, verdict unfollowed 5
- i8251-commands: doc rows 20, doc rows on is 8, entries 6, mame notes 2, note absent 1, note differs 1, verdict absent 1, verdict agrees 10, verdict differs 1

## Total
doc rows 120, doc rows on is 51, entries 22, mame notes 25, note absent 2, note differs 8, note extra 15, verdict absent 2, verdict agrees 46, verdict differs 8, verdict unfollowed 13

Verdict classes are counted per doc row that is not on `is`; `is` rows owe none.

## Callees added to callees.json (mame:)
group_mode, port_mode, port_c_upper_mode, port_c_lower_mode (none:accessor); LOG, LOGSTAT, LOGCOM, LOGMODE, LOGBITS (none:log); BIT (none:macro); printf (none:libc);
side_effects_disabled (none:accessor); m_in_pa_cb, m_in_pb_cb, m_in_pc_cb, m_out_pa_cb, m_out_pb_cb, m_out_pc_cb, m_tri_pa_cb, m_tri_pb_cb, m_tri_pc_cb (engine);
read_mode0, read_mode1, read_mode2, write_mode0, write_mode1, write_mode2, read_pc, output_pc, set_mode, set_pc_bit, set_ibf, set_obf, set_inte, set_inte1, set_inte2, set_intr, check_interrupt (open);
data_r, status_r, data_w, control_w, sync1_w, sync2_w, update_syndet, check_for_tx_start, start_tx, is_tx_enabled, update_tx_empty (open);
mode_w (shared:chip:device:i8251), command_w (shared:i8251:command:0x00..0x1F);
update_rx_ready, update_tx_ready, transmit_register_setup, transmit_register_reset, receive_register_reset, set_data_frame, m_rxrdy_handler, m_txrdy_handler, m_txempty_handler, m_syndet_handler (engine);
m_txd_handler, m_rts_handler, m_dtr_handler (writes).
Decisions I set and then changed while writing, all mine, none pre-existing: output_pc, set_ibf, set_obf, set_inte, set_inte1, set_inte2, set_intr, check_interrupt, set_mode, set_pc_bit (first shared, now open); mode_w, command_w (first open, now shared).

## Documents
- Found and added to knowledge_index/datasheets.json (not scry-core's table): 8251A.raw.txt (Intel 8251A, order 205222-002, text layer), 82C55A.raw.txt (Intel 82C55A CHMOS, order 231256-004, text layer). Captures and PDFs in ~/.local/state/scry/documents/.
- NEEDS-OCR: 8255A https://mark-ogden.uk/files/intel/publications/231308-003%208255_8255A-5%20Programmable%20Peripheral%20Interface-Aug91.pdf (no text layer); 8251 https://mark-ogden.uk/files/intel/publications/205222-003%20intel%208251%20Programmable%20Communications%20Interface-Sep93.pdf (no text layer, not needed).
