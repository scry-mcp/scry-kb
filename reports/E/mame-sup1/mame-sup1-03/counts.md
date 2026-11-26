# Slice mame-sup1-03, dictionary mc68681 (register file of the MC68681 DUART, MAME only)

Entries written: 22 of 22 (every line of entries.tsv).
Entries not written: none.

Rows (22 entries): 144 in all.
- by party: doc 117, mame 27, dosbox-x 0.
- mame notes by class: differs 16, extra 10, absent 1.

Verdicts on the 77 doc rows that owe one (40 more are `on: is` rows, which owe none):
- agrees 60 (closures over MAME lines), differs 16, absent 1, unfollowed 0.
- 2 doc rows are `state: undetermined` (the datasheet says "do not use, indeterminate"); each has a `differs` note saying what MAME does.

Closures written: 236 (agrees, decode, parent, dead, unseen, log).

Callees decided (new entries in callees.json, none changed): read_rx_fifo, write_TX, start_ct, get_ct_rate, baud_updated, get_ct_count (open); is_transmit_register_empty, adjust, enable, read_inport (engine); max, from_ticks (none:libc); get_tx_rate, as_ticks, remaining (none:accessor). calc_baud and isunset were already in the table with the same decision.
Header `engine` of mc68681.json gained: receive_register_reset, transmit_register_reset, is_transmit_register_empty, adjust, enable, read_inport.

Official ranges added to the header `official` of mc68681.json (MC68681.raw.txt): table rows 1169-1178 as needed (1169, 1170, 1171, 1172, 1173, 1174, 1175, 1176, 1177, 1178), section 3 text (921-932, 938-941, 997-1000, 1020-1022), Table 4-4 (1261-1273), CSRB tables (1366-1390, 1415-1438), input port (1548-1552), register descriptions 4.2.3 to 4.2.19 (1669-1683, 1699-1713, 1714-1786, 1834-1837, 1896-1904, 1941-2033).

Documents: MC68681.raw.txt was already in the document table; none found, none added, no NEEDS-OCR.
