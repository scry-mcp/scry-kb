# Slice mame-sup2-03: counts

Entries written: 22 of 22 listed. Entries not written: none.

Dictionaries touched: z80sio-commands (10 entries: 0x08, 0x10, 0x18, 0x20, 0x28, 0x30, 0x38, 0x40, 0x80, 0xC0; the dictionary header's official range now ends at 10705 and four layout/elsewhere closures were added), z80scc-device (1, new file), z80scc (11 entries, WR0 to WR10, new file).

Rows by party: {'doc, on is': 151, 'doc, on other': 86, 'mame note': 21}

Verdicts by class (notes counted by their vs; agrees and unfollowed counted by closure): {'unfollowed closures': 10, 'agrees (nothing) closures': 2, 'note extra': 8, 'agrees closures': 89, 'note differs': 11, 'note place': 2}

Callees added to callees.json: tx_setup, advance_rx_fifo (engine); return_from_interrupt, update_rts, check_dma_request (open); get_stop_bits, stop_bits_tostring (none:accessor); m_out_wreq_cb (writes). Changed: reset_ext_status engine to open, reset_interrupts engine to open, device_reset none to open (slice 02 had set the first two as engine; neither dictionary of slice 02 used them as engine; their checks stay at rc 0). Header engine lists extended: z80sio-commands (tx_setup, clear_interrupt, advance_rx_fifo, update_rx_int, check_interrupts, interrupt_priorities), z80scc (check_interrupts, set_dtr, update_serial, receive_register_reset, safe_transmit_register_reset, data_write, reset).

Documents: found and added to the lane's document table, SCC-UserManual-1992.raw.txt (Zilog SCC Serial Communications Controller user's manual, 1992, class maker-guide, text layer is an OCR from a scan, 324 pages; fetched from the bitsavers mirror at mirrorservice.org; the bitsavers.org URL answers 403 to curl, so it is listed as the archive URL unverified). NEEDS-OCR: none. Zilog's own UM0109 (current SCC/ESCC manual) answers 403 on zilog.com and its Wayback copy arrives cut at 1 MiB, so it was not used.
