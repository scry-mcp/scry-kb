# Slice mame-sup1-02 counts

Entries written: 22 of 22 listed; not written: 0.

Entries: i8251-commands:0xC0..0xDF, i8251-commands:0xE0..0xFF, 6821pia-device:pia6821, pia6821:0x00:read, pia6821:0x00:write, pia6821:0x01:read, pia6821:0x01:write, pia6821:0x02:read, pia6821:0x02:write, pia6821:0x03:read, pia6821:0x03:write, 6850acia-device:acia6850, acia6850:0x00:read, acia6850:0x00:write, acia6850:0x01:read, acia6850:0x01:write, mc68681-device:mc68681, mc68681:0x00:read, mc68681:0x00:write, mc68681:0x01:read, mc68681:0x01:write, mc68681:0x02:read 

Rows by party: {'doc': 141, 'mame': 53} 

Notes by vs: {'extra': 28, 'differs': 25} 

Verdict closures (count of closures, several agrees on one row are one verdict): {'agrees': 153, 'unfollowed': 6} 

Callees added (all `mame:` names, none changed): see `writer/w/callees_added.txt` (PIA: log and decoder accessors, output handlers `writes`, region functions `open`; ACIA: output_txd, output_rts, output_irq, calculate_txirq, calculate_rxirq, delayed_output_irq `open`, m_irq_handler `writes`, synchronize/scheduler/timer_expired_delegate `engine`; DUART: write_irq, write_outport, set_ISR_bits, clear_ISR_bits, write_a_tx..write_d_tx `writes`, read_chan_reg, write_chan_reg, write_MR, recalc_framing, rx_fifo_push, calc_baud, duart_channel::update_interrupts, duart_base_device::device_reset `open`, write_CR and the serial-interface calls `engine`).

Documents: found and added to the table `pkg/knowledge_index/datasheets.json`: MC6821 (Motorola, DS9435-R3, text layer), MC6850 (Motorola, DS9493R4, OCR), MC68681 (Motorola advance information, September 1985, OCR); PDFs and `pdftotext -raw` captures in `~/.local/state/scry/documents/`. NEEDS-OCR: none.
