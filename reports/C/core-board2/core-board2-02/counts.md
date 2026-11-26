# core-board2-02 counts

Entries written: 22 of 22 (mc146818 3, mc6845-device 1, mc6845 18). Not written: none.

## Rows, verdicts and notes (my entries only)
- mc146818 (0x0C, 0x0D, 0x0E..0x3F): rows doc 36, mame 4, dosbox-x 19; agrees closures 49 (9 of them "nothing"), unfollowed 0; notes differs 19, absent 3, extra 1, place 0
- mc6845-device (chip:device:mc6845): rows doc 12, mame 5, dosbox-x 0; agrees closures 2; notes differs 4, absent 0, extra 0, place 1
- mc6845 (R0..R17): rows doc 106, mame 21, dosbox-x 43; agrees closures 103 (3 of them "nothing"); notes differs 55, absent 0, extra 9, place 0

## Callees added: 6
dosbox-x:VGA_StartResize (engine), mame:m_out_de_cb, mame:m_out_hsync_cb, mame:m_out_vsync_cb (writes), mame:enabled (none:accessor), mame:cclks_to_attotime (engine). No existing decision changed.

## Headers touched
- mc146818: official ranges 698-707, 713-716 (RAM) and 1053-1100 (registers C and D) added; lines 708-712 (what holding the dividers in reset or setting SET does) left undeclared because their behaviour is the rows of Registers A and B of the earlier slice.
- mc6845: header created (official ranges 561-565, 586-606, 637-657, 672-748, 865-927; engine list VGA_StartResize).
- mc6845-device: header created (official ranges 3-9, 458-468, 536-551; engine list adjust, cclks_to_attotime).

## Documents
- Found and added to the table: MC6845.raw.txt (Motorola MC6845 CRTC datasheet; the PDF carries an Acrobat OCR text layer, so class maker-datasheet, text ocr). Copy kept in ~/.local/state/scry/documents/MC6845.pdf and MC6845.raw.txt; second URL is the Wayback copy, byte-identical to the file read.
- Already in the table and used: MC146818A.raw.txt.
- NEEDS-OCR: none.

## Audit
Three read-only audits (opt-postwork-auditor, sonnet), split by size: the mc146818 entries, mc6845 R0..R8 with the chip entry, mc6845 R9..R17. Findings verified by reading the sources; those that stood were fixed (see the last message).
