SLICE
mame-sup1-02: i8251-commands (2 entries), 6821pia-device, pia6821, 6850acia-device, acia6850, mc68681-device, mc68681 (5 entries). The six dictionaries are new files in the dictionaries folder. The i8251-commands entries were added to the existing file.

WRITTEN
22 of 22, none left over:
- i8251-commands: 0xC0..0xDF, 0xE0..0xFF.
- 6821pia-device: pia6821.
- pia6821: 0x00, 0x01, 0x02 and 0x03, each read and write (8 entries).
- 6850acia-device: acia6850.
- acia6850: 0x00 read (status), 0x00 write (control), 0x01 read (receive data), 0x01 write (transmit data).
- mc68681-device: mc68681.
- mc68681: 0x00 read, 0x00 write, 0x01 read (SRA), 0x01 write (CSRA), 0x02 read (BRG test).

Counts are in `counts.md`: 141 doc rows and 53 MAME notes (28 `extra`, 25 `differs`, no `absent`). The 153 `agrees` closures and 6 `unfollowed` closures are counted individually, not as verdicts per row.

NOT WRITTEN
None. Some official lines stay outside the declared ranges, so no row covers them:
- The 6850 status bits for FE, OVRN, PE and IRQ.
- The 6850 DCD lines (481-489).
- The 68681 SRA clear-on-read halves.
- Control register bits 7 and 6 of the PIA, apart from what the register rows quote.

CHECK
`rows check --partial` exit codes:

| Dictionary | Exit code |
|---|---|
| i8251-commands | 0 |
| 6821pia-device | 0 |
| pia6821 | 0 |
| 6850acia-device | 0 |
| acia6850 | 0 |
| mc68681-device | 0 |
| mc68681 | 0 |

The same seven also give 0 without `--partial` in the shared folder, with sibling files from slice 01 present. The outputs are `check-<dictionary>.txt` and `check-final-<dictionary>.txt`.

The audit (`opt-postwork-auditor`, sonnet) returned 25 findings. I corrected the sentences and verdicts that fell short and re-ran the checks. Fixes:
- Dropped "no reset pin" from the ACIA reset row.
- Dropped the "MAME stores" claim from a doc row.
- Added the missing conditions to the "logs once" notes.
- Moved the PIA bit 7 verdict (lines 559-560) onto the bit 7 row.
- Split the ACIA master-reset status row, so MAME keeping TDRE set is now a `differs` note.
- Reworded doc rows whose quotes started mid-sentence.

I kept the rows of the form "bit X is stored; the text says...". The recipe asks for that wording on stored bits.

DOCUMENTS
Found and added to `pkg/knowledge_index/datasheets.json`, with PDF and `pdftotext -raw` capture in `~/.local/state/scry/documents/`:
- **MC6821:** Motorola DS9435-R3, text layer, from the Apple-1 replica repo on git.applefritter.com. Second URL: xdevs.com copy, with a different PDF producer; I diffed the first 300 words and they differ.
- **MC6850:** Motorola DS9493R4, 1985, from ampnuts. It is a 600 dpi scan with a text layer, so I marked it `ocr`. Second URL: the archive.org item.
- **MC68681:** Motorola advance information, September 1985 (also covers the MC2681 and MC2682), from the bitsavers mirror at mirrorservice.org, `ocr`. The bitsavers.org URL is the second URL; it answers 403 to curl, so I did not fetch it.
- NEEDS-OCR: none.

OLD ENTRY WRONG
- `i8251-commands` 0xC0..0xDF and 0xE0..0xFF: the old entries describe the mode instruction (stop bits, sync character, external sync). The datasheet gives no text of its own for these bit combinations, and `command_w` treats the bits one by one.
- `pia6821` and `acia6850`: the old entries named the right addresses and the new rows match them. Nothing in them contradicts the lines.
- `mc68681` 0x02, "BRG test": the datasheet calls it "Do Not Access", with a warning against reading. The old name comes from MAME's own register-name table.

QUESTIONS
1. `i8251-commands` 0xC0 and 0xE0 have no official lines of their own. The siblings from slice 01 already own the Internal Reset, Enter Hunt and RTS lines, and `rows check` refuses a region held by two entries, and an `official` entry with no region.
   - What I did: I gave each of the two a different official region: lines 578-582 and 751-755 for 0xC0, line 838-853 for 0xE0. I added those ranges to the header `official` list.
   - The rows are weak: they say little about "110" and "111" as combinations. The command byte is a bit field, so a single ranged key 0x00..0xFF would fit better, but that edits slice 01's entries.
2. A passing `agrees` over lines that hold only calls is refused per closure, even when the same row cites the callee body in another closure. So a call to an `open` callee needs `decode` or a callee decision. This is a rule of the check, not blocked work.
3. Declaring `unfollowed` on a call to an `engine` callee needs the name in the dictionary header's `engine` list too. The callee table alone does not close the item.
4. For mame-sup1-03/04, which write into `mc68681` after me:
   - `calc_baud` is a region of my CSRA entry (`mc68681:register:0x01:write`). The channel B clock-select entry has to call it as shared.
   - `duart_base_device::read` and `duart_base_device::write` appear as regions in my entries by case (0x00, 0x01, 0x02).
   - The mame callee `read` is already bound to `x1010`, so I used `Class::name` for the two DUART read/write functions.

CALLEES
All added, none changed, in the shared `callees.json`. The full list is `writer/w/callees_added.txt`, which includes one stray `mame:m_in_ca1_pushed` I added by mistake.
- PIA: log and decoder accessors set to `none:*`; output handlers `writes`; the region functions `open`.
- ACIA:
  - `output_txd`, `output_rts`, `output_irq`, `calculate_txirq`, `calculate_rxirq` and `delayed_output_irq` `open`.
  - `m_irq_handler` `writes`.
  - `synchronize`, `scheduler` and `timer_expired_delegate` `engine`.
- DUART:
  - `write_irq`, `write_outport`, `set_ISR_bits`, `clear_ISR_bits` and `write_a_tx..write_d_tx` `writes`.
  - `read_chan_reg`, `write_chan_reg`, `write_MR`, `recalc_framing`, `rx_fifo_push`, `calc_baud`, `duart_channel::update_interrupts` and `duart_base_device::device_reset` `open`.
  - `write_CR` and the serial-interface calls `engine`. Whoever writes the command register entries will want `write_CR` as `open`, which means changing my `engine` decision. I did not touch it.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup1/mame-sup1-02/`:
- check-*.txt
- check-final-*.txt
- review-*.txt
- counts.md
- times.tsv