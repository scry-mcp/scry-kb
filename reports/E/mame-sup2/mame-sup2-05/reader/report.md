SLICE mame-sup2-05 (entries 33, dictionaries z80scc, z80scc-ports, z80scc-commands)

Rows read: 185
Closures read: 41 (36 `agrees`, 5 `unfollowed`)

Verdict counts: ok 191, over 25, wrong 2, vs 4, agrees-no 4

Every line that is not `ok` (dictionary, entry id, row, verdict, evidence):

```
z80scc	z80scc:register:0x0B:read	4	wrong	scc_register_read line 1668 and 1683 remap reg 11 to 15 before the switch, and 1676 sends it to m_wr10, so do_sccreg_rr11 (1605-1612) is never reached; RR11 returns do_sccreg_rr15's m_wr15 & 0xfa (1650), the RR15 image itself
z80scc	z80scc:register:0x0B:write	13	over	says MAME stores the field, but m_wr11 = data at 2081 is outside its quotes (true around: mame:src/devices/machine/z80scc.cpp:2081)
z80scc	z80scc:register:0x0B:write	14	over	says MAME stores the field, but m_wr11 = data at 2081 is outside its quotes (true around: mame:src/devices/machine/z80scc.cpp:2081)
z80scc	z80scc:register:0x0E:write	1	over	lines 7579-7581 say only 'some miscellaneous control bits'; 'for the transmitter and receiver' is not in them (true around: datasheet:SCC-UserManual-1992.raw.txt:7682-7699)
z80scc	z80scc:register:0x0E:write	20	wrong	line 2185 logs the null command as 'Null Command', not as not implemented, so 'each DPLL command' is false; 'stores the byte' is not in its quotes (m_wr14 = data at 2255)
z80scc	z80scc:register:0x0E:write	21	over	'the DPLL is not modelled' is not shown by the reset masks at 513-516 and 1149-1150 (true around: mame:src/devices/machine/z80scc.cpp:2207-2238)
z80scc	z80scc:register:0x0E:write	agrees mame 9	agrees-no	cites 1203-1206, which route the data back and to TxD, but show nothing ignoring /CTS or /DCD as enables: cts_w at 2597-2621 sets WR5_TX_ENABLE (2610) and dcd_w at 2634-2658 sets WR3_RX_ENABLE (2647), neither testing loopback
z80scc	z80scc:register:0x0F:write	12	over	the lines print 'OCO Interrupt Enable' and 'OCO pin' (OCR of DCD); 'DCD' is not in them (true around: datasheet:SCC-UserManual-1992.raw.txt:7941-7942, 'the DCD IE bit in WR15')
z80scc	z80scc:register:0x0F:write	20	over	'stores the byte' is not in the quoted 1554-1558 (m_wr15 = data at 2280); the logerror string and the return 0 are the row's other claims
z80scc	z80scc:register:0x0F:write	22	over	line 2277 prints WR15NO; that it reads 'not implemented' is defined at 2265, outside the quotes (true around: mame:src/devices/machine/z80scc.cpp:2264-2265)
z80scc	z80scc:register:0x0F:write	23	over	line 2276 prints WR15NO, defined as 'not implemented' at 2265, outside the quotes (true around: mame:src/devices/machine/z80scc.cpp:2264-2265)
z80scc	z80scc:register:0x0F:write	24	over	2695-2696 hold only the condition and the opening brace; the interrupt is raised at 2700, and 2274 prints WR15NO, defined at 2265 (true around: mame:src/devices/machine/z80scc.cpp:2700 and 2265)
z80scc	z80scc:register:0x0F:write	25	over	line 2271 prints WR15NO, defined as 'not implemented' at 2265, outside the quotes (true around: mame:src/devices/machine/z80scc.cpp:2264-2265)
z80scc	z80scc:register:0x0F:write	26	over	line 2270 prints WR15NO, defined as 'not implemented' at 2265, outside the quotes (true around: mame:src/devices/machine/z80scc.cpp:2264-2265)
z80scc	z80scc:register:0x10:write	12	vs	the sentence shows no difference from row 4: 1672-1678 do exactly the mapping the row describes; the departure is the extra WR15 D2 gate at z80scc.cpp:1664,1670, which is not cited
z80scc	z80scc:register:0x10:write	13	over	'the document puts that level in D5' is right, but 1252-1256 test the constant WR7P_TX_FIFO_EMPTY, whose 0x04 is at z80scc.cpp:281, not cited (true around: mame:src/devices/machine/z80scc.cpp:281)
z80scc	z80scc:register:0x10:write	14	over	'bit 0x04' rests on WR7P_TX_FIFO_EMPTY = 0x04 at z80scc.cpp:281, not in the quoted 1252-1256 (true around: mame:src/devices/machine/z80scc.cpp:281)
z80scc	z80scc:register:0x10:write	15	over	the cited 1995-2001 is the WR7 write handler, not where the DTR timing would be read; the file's only m_wr7p reads are 1253, 1638, 1672, 1696, none for this feature (true around: mame:src/devices/machine/z80scc.cpp:1253,1638,1672,1696)
z80scc	z80scc:register:0x10:write	16	over	the cited 1995-2001 is the WR7 write handler, not where the Rx FIFO level would be read; the file's only m_wr7p reads are 1253, 1638, 1672, 1696, none for this feature (true around: mame:src/devices/machine/z80scc.cpp:1253,1638,1672,1696)
z80scc	z80scc:register:0x10:write	17	over	the cited 1995-2001 is the WR7 write handler, not where the EOM reset would be read; the file's only m_wr7p reads are 1253, 1638, 1672, 1696, none for this feature (true around: mame:src/devices/machine/z80scc.cpp:1253,1638,1672,1696)
z80scc	z80scc:register:0x10:write	18	over	the cited 1995-2001 is the WR7 write handler, not where the SDLC flag would be read; the file's only m_wr7p reads are 1253, 1638, 1672, 1696, none for this feature (true around: mame:src/devices/machine/z80scc.cpp:1253,1638,1672,1696)
z80scc-ports	z80scc:register:0x100:read	3	over	905-907 show the two bit decodes only; the call to the selected channel's read is at z80scc.cpp:917, not quoted (true around: mame:src/devices/machine/z80scc.cpp:917)
z80scc-ports	z80scc:register:0x100:write	3	over	925-927 show the two decodes only; the data or control writes are at z80scc.cpp:937-940, not quoted (true around: mame:src/devices/machine/z80scc.cpp:937-940)
z80scc-ports	z80scc:register:0x101:read	1	over	lines 982-983 give the gating only 'if the Z85X30 is the highest priority device requesting an interrupt'; the row states it unconditionally
z80scc-ports	z80scc:register:0x101:read	3	over	'the reverse of dc_ab_r' is a statement about 905-906, not in the quoted 948-950 (true around: mame:src/devices/machine/z80scc.cpp:905-906)
z80scc-ports	z80scc:register:0x101:write	3	over	'the reverse of dc_ab_w' is a statement about 925-926, not in the quoted 969-971 (true around: mame:src/devices/machine/z80scc.cpp:925-926)
z80scc-ports	z80scc:register:0x104:read	agrees mame 3	agrees-no	1723-1733 hold the pointer clear, the mask and the call, but the pointer read is at 1719-1720 and the return of data at 1735, both outside; scc_register_read is engine
z80scc-ports	z80scc:register:0x105:read	agrees mame 2	agrees-no	1723-1733 hold the pointer clear and a masked call; the pointer read is at 1719-1720, outside, so the row's 'through the three pointer bits' is not shown by the cited lines
z80scc-ports	z80scc:register:0x106:read	6	vs	the cited lines do exactly what row 2 says (846-850 branch on the shift-right bit and re-decode); no difference from row 2 appears, though the shift-left mapping at 834-836 (bit 4) departs from row 5's AD5 and is not named
z80scc-ports	z80scc:register:0x107:read	4	vs	official lines 968-970 speak of returning a vector encoded with the pending type, the subject of this note, so it is a differs against row 2 or 3 rather than an extra; also the m1_r call at 825 and the conditions at 600-601 are not among its quotes
z80scc-ports	z80scc:register:0x107:read	agrees mame 3	agrees-no	825 returns z80daisy_irq_ack(), a callee the table leaves engine; nothing in the cited line shows the IEI condition, the /RD strobe or the vector
z80scc-commands	z80scc:command:0x40..0x7F	2	over	the row says 'except SDLC' but 6272 prints 'except SOLC', an OCR of the document's own SDLC (true around: datasheet:SCC-UserManual-1992.raw.txt:456,7080)
z80scc-commands	z80scc:command:0x40..0x7F	3	over	the row says 'In SDLC mode' but 6277 prints 'in SOLC mode' (true around: datasheet:SCC-UserManual-1992.raw.txt:456,7080)
z80scc-commands	z80scc:command:0xC0..0xFF	3	over	the row says 'In SDLC mode' but 6290 prints 'lnSOLC mode' (true around: datasheet:SCC-UserManual-1992.raw.txt:456,7080)
z80scc-commands	z80scc:command:0x110	4	vs	the sentence shows MAME doing row 1's job (1779 recomputes the latch with update_extint, 802-811 release it when no masked bit differs, 1780 re-checks the line), so no difference appears; a differs note needs the departure
```

Files written, both in the reader folder of the slice: `reader.tsv` (226 lines) and `times.tsv` (start and end). Nothing else was edited or created.