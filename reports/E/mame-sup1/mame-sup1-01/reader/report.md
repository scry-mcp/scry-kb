SLICE mame-sup1-01

- Rows read: 145 (doc rows and mame notes), across 22 entries in the 6 dictionaries.
- Closures read: 59 (`agrees` and `unfollowed`).
- Output: `reader.tsv` (204 lines) and `times.tsv` are in my folder.

Verdict counts over all 204 lines:

| Verdict | Count |
|---|---|
| ok | 166 |
| over | 17 |
| agrees-no | 10 |
| unreadable | 5 |
| vs | 3 |
| wrong | 2 |
| unfollowed-no | 1 |
| party | 0 |

Lines that are not `ok` (dictionary | entry | row):

**i8255-device**
- chip:device:i8255 row 9: over. "In mode 1 input" is not in lines 306-313. True around: datasheet:82C55A.raw.txt 285-298.
- chip:device:i8255 row 13: over. "In mode 1 output" is not in lines 334-339. True around: 82C55A.raw.txt 285-290 and the "Output Control Signal Definition" heading near 322.
- chip:device:i8255 row 118: over. Lines 123, 133 and 143 are the setters and show only a store, not that the bit set/reset command calls them. True around: i8255.cpp:651-692. The class `extra` is also doubtful, because 82C55A.raw.txt 314-317 ("INTE A controlled by bit set/reset of PC4") speaks of INTE.

**i8255**
- 0x00 read row 104: over. The lines hold the clears but not "mode 1" or "port A an input". True around: i8255.cpp:291-313, 322-335.
- 0x00 write row 103: over. "Mode 1 with port A an output" is in lines 454-456, not quoted. True around: i8255.cpp:454-471, 477-488.
- 0x00 write row 104: vs. Official row 2 speaks of a write of port A, so a write that does nothing for an input port should be an `absent` naming row 2.
- 0x00 write agrees on row 2: agrees-no. Lines 440-450 and 456-465 write only when the port is an output, so they do only part of the row.
- 0x01 read row 103: over. Same as 0x00 read row 104. True around: i8255.cpp:291-313.
- 0x01 write row 103: over. True around: i8255.cpp:454-471.
- 0x01 write row 104: vs. Same as 0x00 write row 104, against row 2 (82C55A.raw.txt 59).
- 0x01 write agrees on row 2: agrees-no. Same reason as 0x00 write.
- 0x02 read agrees on row 4: agrees-no. The cited lines 370, 376, 391, 393 and 415 are only the INTE bits. The first half (the other lines placed on the bus) is at 355, 383, 405 and 428-432.
- 0x02 read agrees on row 6: agrees-no. "D7 and D6 are I/O" is not shown. Line 377 `mask |= 0xc0` is missing.
- 0x02 read agrees on row 7: agrees-no. "D5 and D4 are I/O" is not shown. Line 371 `mask |= 0x30` is missing.
- 0x02 write row 104: over. Lines 516-525 only set the mask. "From the data written" needs lines 564-566 and 769. True around: i8255.cpp:564-566, 769.

**i8255-commands**
- 0x80..0xFF row 108: over. "Applies the directions" is not in the lines (572 and 574-581 only store and alter `m_control`). True around: i8255.cpp:161-200 (`port_mode` and `port_c_lower_mode`).
- 0x00..0x7F unfollowed on row 8: unfollowed-no. Cases 2, 4 and 6 of lines 650-693 show the bit-to-INTE mapping by themselves. Only the store inside the callee lies elsewhere.

**i8251-device**
- Row 4: over. Line 272 starts mid-sentence and reads "eTS = O". "The transmitter begins" and "CTS = 0" are not in 272-275. True around: 8251A.raw.txt 271-272.
- Row 7: over. "SYNDET/BRKDET pin" comes from the heading at 450-451, not from 452-455. True around: 8251A.raw.txt 450-455.
- Row 10: unreadable. Line 648 is too damaged to carry "1x" and "16x".
- Row 12: unreadable. Lines 657-659 carry no legible "ODD".
- Row 13: unreadable. Line 663 garbles "1.5".
- Row 120: wrong. Line 531 `m_br_factor = 1` sets the baud factor to 1; it does not clear it.
- Row 121: over. Line 464 alone shows `!BIT(m_command, 3)`. "Send-break" and "idle transmitter path" come from 445-463. True around: i8251.cpp:445-466.
- Row 122: over. Line 459 clears the TX_EMPTY status bit. "So TxEMPTY drops" is the pin update at line 468, not cited. True around: i8251.cpp:468.
- Row 123: vs. "Sets 1x baud" (line 668) is a subject official row 10 speaks of (8251A.raw.txt 644-649). Agrees on row 10 already cites 668. The rest of the sentence is `extra`.
- Row 124: wrong. Line 724 `m_tx_sync_shift = 8` sets the shift to 8; it does not clear it.

**i8251**
- 0x00 write row 104: over. Line 379 `transmit_register_setup` is "loads the transmit register" and is not cited. True around: i8251.cpp:376-382.
- 0x00 write agrees on row 3: agrees-no. Line 792 clears the TX_READY status bit only. The row speaks of the TxRDY output, updated by the call at 794, which is not cited.
- 0x01 write row 5: over. "Command instructions may be written after it" is at 563-565, past the quoted 559-563. True around: 8251A.raw.txt 563-565.
- 0x01 write agrees on row 4: agrees-no. The lines show the SYNC bytes being stored, but not that the mode instruction enables them. That flag is set at i8251.cpp:718.

**i8251-commands**
- 0x00..0x1F row 1: unreadable. Line 883 garbles EH, RxE, DTR and TxEN.
- 0x20..0x3F row 2: unreadable. In lines 906-907 both "RTS" and "zero" are damaged (`ATS`, `ll1FO`).
- 0x80..0x9F row 5: over. "Return to HUNT" is on the next line. True around: 8251A.raw.txt 812-813.
- 0x80..0x9F row 106: over. Lines 584-585 are only the hunt-on branch. "Only clears the external sync flag" ignores 580-583. True around: i8251.cpp:580-585.
- 0x80..0x9F agrees on row 2: agrees-no. Lines 580-585 do more than the row says: 581 `update_syndet(false)` and 585 `m_ext_syn_set = false`, with no `extra` note for them.
- 0x80..0x9F agrees on row 3: agrees-no. Same extra effects, no note.
- 0xA0..0xBF agrees on row 2: agrees-no. Line 581 `update_syndet(false)` runs in asynchronous mode too, so the lines do not show "no effect".

I judged `ok` on the OCR-noisy doc rows where the word is recoverable in context (`lerO`, `TKO`, `disatJje`). I marked `unreadable` only where a key token (1x, 16x, ODD, 1.5, the RTS "zero") is not legible.