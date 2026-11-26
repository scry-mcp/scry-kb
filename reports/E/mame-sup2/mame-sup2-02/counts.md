# Slice mame-sup2-02: counts

Entries written: 22 of 22 listed. Entries not written: none.

Dictionaries touched: upd1990a-commands (entries 0x0B to 0x0F), z80sio-device (1), z80sio (11: RR0 to RR2, WR0 to WR7), z80sio-ports (4), z80sio-commands (entry 0x00 only; the other seven commands are the next slice's).

Rows by party: {'doc': 171, 'doc on is': 96, 'doc on other': 75, 'mame note': 19}

Verdicts by class (one count per doc row closed; notes counted by their vs): {'unfollowed (rows)': 9, 'note absent': 3, 'agrees (nothing) (rows)': 4, 'note extra': 6, 'note differs': 6, 'agrees (rows)': 53, 'note place': 4}

Callees added to callees.json: LOGSETUP, LOGR, LOGINT, LOGCMD, LOGTX, LOGRX, LOGBIT, LOGSYNC, LOGSDLC, LOGSDLCRX, LOGSDLCTX, logerror, LOGMASKED, LOGRTS, LOG, LOGDCD, LOGCTS, LOGRCV (none:log); owner, tag, was_allowed, side_effects_disabled (none:accessor); begin, end, find_if, size (none:libc); BIT (none:macro); save_item (none:macro, already there); out_txd_cb, out_rts_cb, out_dtr_cb, m_out_wrdy_cb (writes); set_rts, set_dtr, update_dtr_rts_break, get_tx_word_length, get_rx_word_length, get_clock_mode, receive_allowed, transmit_allowed, update_wait_ready, read_ext, trigger_ext_int, trigger_interrupt, read_vector, do_sioreg_wr1..wr5, do_sioreg_rr0..rr2, control_read, control_write (open); transmit_enable, clear_interrupt, receive_enabled, enter_hunt_mode, check_interrupts, update_rr1, update_rx_int, interrupt_priorities, get_special_rx_mask, reset_ext_status, reset_interrupts, data_read, data_write (engine). Changed: get_tx_empty engine to open (own earlier decision, nobody else used it).

Documents: found and added to the lane's document table, UM0081.raw.txt (Zilog Z80 CPU Peripherals User Manual UM008101-0601, class maker-guide, text layer, 330 pages). NEEDS-OCR: none. Z80 SIO Product Specification Feb 1980 (bitsavers) was seen and not used: scanned with an OCR layer whose register figures are scrambled.
