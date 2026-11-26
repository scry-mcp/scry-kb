SLICE core-board2-01 (lane core-board2)

Rows read: 236 (doc rows plus emulator notes). Closures read: 227 (agrees and unfollowed). Entries: 22 of 22 (ins8250-device 1, ins8250 8, mc146818-device 1, mc146818 12). All 463 verdict lines are in `reader/reader.tsv` and match the review files one for one. `times.tsv` has the start and end timestamps.

Verdicts: ok 388, over 26, agrees-no 39, vs 5, unreadable 3, wrong 2, unfollowed-no 0, party 0.

I opened `counts.md` in the slice folder while listing it, before I saw it was the writer's file. I did not use it for any verdict.

Every line that is not ok follows. Full evidence for each is in `reader.tsv`. "T/a" means "true around", the wider quote that fixes an `over`.

**ins8250-device**
- row 8, over: "no interrupt pending" is not in line 581. T/a INS8250.raw.txt:1026.
- row 13, over: "inactive" is not in lines 591-594. T/a INS8250.raw.txt:511-526.
- agrees mame 12, agrees-no: only line 709 is cited. Bits 7-4 coming from the inputs is `update_msr()` at line 708, which is not cited.
- agrees mame 6, agrees-no: INTR going low is not shown. `m_out_int_cb(0)` is at ins8250.cpp:186-218.

**ins8250 0x00**
- row 101, over: "waits behind a busy shift rgister" and "a full FIFO drops it" are not in lines 526-530. T/a serialport.cpp:540-550.
- row 102, over: "byte time and port rate are recomputed" is the body of `changeLineProperties`. T/a serialport.cpp:234-249.
- agrees mame 2, agrees-no: line 506 `return data` does not show `data` is the Receiver Buffer. The assignment `data = m_regs.rbr` is not cited.
- agrees dosbox-x 2, agrees-no: line 584 `return data` does not show the source. `rxfifo->getb()` near serialport.cpp:566 is not cited.

**ins8250 0x01**
- row 6, over: line 1037 reads "the HRand" (OCR damage), so the Interrupt Identification register is not named. T/a INS8250.raw.txt:1012-1013.

**ins8250 0x02**
- row 4, over: the lines give the bit patterns, but "Bits 2, 1 and 0" comes from the header. T/a INS8250.raw.txt:980.
- rows 6, 7, 8, 9, over: lines 988-989, 990-991, 996-999 and 1004-1005 are the reset-control cells only. "Resets" comes from the column header. T/a INS8250.raw.txt:983-1005.
- row 11, over: "change" and "Table V" are not in the lines. T/a INS8250.raw.txt:976.
- row 201 (dosbox), over: `FIFO_STATUS_ACTIVE` as bits 6-7 and the 0xC read are not in the cited lines. T/a serialport.h:430 and serialport.cpp:354.
- row 101 (mame), over: lines 205-206 do not show the branch is inside Received Data Available, nor the constant. T/a ins8250.cpp:161 and 202-206.
- row 102 (mame), over: "which a write at 0x02 reaches" is not in ins8250.h:57. T/a ins8250.cpp:298-299.
- agrees mame 2, agrees-no: the fourth priority level (MODEM Status) has no branch in the cited lines.
- agrees mame 4, agrees-no: bit 0 is cleared at line 212, which is not cited, and no line shows MODEM Status reading 000.
- agrees mame 14, agrees-no: `return data` at line 506 alone; `data = m_regs.iir` at line 464 is not cited.
- agrees dosbox-x 7, agrees-no: line 581 clears the interrupt only if usage is below the FIFO threshold. The row says unconditionally, so this is a differs.
- agrees dosbox-x 14, agrees-no: `return retval` at line 643 alone; `retval = ISR` at line 637 is not cited.

**ins8250 0x03**
- agrees mame 10, agrees-no: in loopback, lines 346-349 send the break to `rx_w` and not to SOUT. The row does not say that.
- agrees mame 3, agrees-no: `return data` alone; `data = m_regs.lcr` is not cited.

**ins8250 0x04**
- row 201 (dosbox), vs: the note is about the RTS and DTR lines but is a differs on row 9 (SOUT marking). The row that speaks of the four outputs in loopback is row 10.
- row 101 (mame), vs: row 10 speaks of the four outputs in loopback, so this is a differs or absent on row 10, not an extra. "inactive" is also not in lines 375-378. T/a INS8250.raw.txt:511-526.
- agrees mame 11, agrees-no: `return data` alone; `data = m_regs.mcr` is not cited.
- agrees dosbox-x 3, 5, 6, 7, agrees-no: lines 817-820 store a state variable. The bit test, the output level and the line driving are not in the cited line.
- agrees dosbox-x 11, agrees-no: bits 5-7 being 0 needs `retval=0` at serialport.cpp:731, which is not cited.

**ins8250 0x05**
- row 2, over: "A read at address 5 returns" is not in lines 918-920. T/a INS8250.raw.txt:441 and 973.
- row 205 (dosbox), over: `FIFO_ERROR` as bit 7 is not in line 835. T/a serialport.h:431.
- row 206 (dosbox), vs: row 7 speaks of when the framing error bit is set, so a break setting it is not an extra.
- row 207 (dosbox), over: "which unlisted write offsets reach" is the dispatch default. T/a serialport.cpp:211-212.
- row 101 (mame), over: "reads as 1" needs the read path. T/a ins8250.cpp:480.
- agrees mame 2, agrees-no: `return data` alone; `data = m_regs.lsr` at line 480 is not cited.
- agrees dosbox-x 6, 7, 8, agrees-no: line 430 `LSR |= error` ORs a caller-supplied byte. Nothing shows bit 2, 3 or 4 is set, or when.
- agrees dosbox-x 2, agrees-no: `return retval` at line 838; its construction at 833-837 is not cited.

**ins8250 0x06**
- row 2, over: "A read at address 6 returns" is not in lines 1094-1096. T/a INS8250.raw.txt:442.
- agrees mame 3, 4, 5, 7, agrees-no: line 638 `msr = data | change` alone. The XOR and the bit-to-input mapping at 628 and 635 are not cited.
- agrees mame 2, agrees-no: `return data` alone; `data = m_regs.msr` at line 490 is not cited.
- agrees dosbox-x 6, agrees-no: lines 951-953 set `d_ri` when the new value is false. The polarity of "low to high" is not shown.
- agrees dosbox-x 9, 10, 11, 12, agrees-no: the bit equals the flag (`if (cts)` and the like). No complement of the input is shown.
- agrees dosbox-x 2, agrees-no: `return retval` at line 887; its construction at 857-886 is not cited.

**mc146818-device**
- row 4, over: "may misread the UIE bit" is the writer's guess. No line of 480-493 names UIE.
- row 201 (dosbox), vs: rows 2, 3 and 9 speak of reset clearing the PIE, AIE and SQWE bits, which are bits of the register line 587 writes. Only the register 0x0A part is a pure extra.
- row 202 (dosbox), over: "base memory size" is not in lines 592-593. T/a cmos.cpp:591 (the comment).
- agrees mame 9, agrees-no: lines 105-106 also drive the SQW output low. The row does not say that, and no extra note records it.

**mc146818 0x04**
- row 4, over: "12-hour" is damaged in lines 614-616. T/a MC146818A.raw.txt:665-669.
- row 6, unreadable: "changed w" is destroyed in line 613, so the sentence is reconstructed.

**mc146818 0x0A**
- row 1, over: "from bit 7 down to bit 0" is not in lines 944 and 947. T/a MC146818A.raw.txt:945-946.
- row 201 (dosbox), over: "never while SET is 1" needs the line that sets `lock` from the SET bit. T/a cmos.cpp:357.
- row 101 (mame), wrong: lines 701-702 clear UIE from `data` before the store when SET rises, so "stores the byte" is not accurate.

**mc146818 0x0B**
- rows 10 and 12, unreadable: the predicate is destroyed in lines 1017-1019 and 1023-1025.
- row 13, over: "going high" is not readable in line 1026.
- row 203 (dosbox), over: "that sets AF" is the body of `cmos_checkalarm`. T/a cmos.cpp:146-149.
- row 101 (mame), wrong: same UIE clearing at lines 701-702 as on 0x0A.
- row 102 (mame), vs: `mc146818.h:117` is a TODO comment that shows no difference from row 20. It should be an absent with the whole update body cited.
- agrees mame 15, agrees-no: the second half of the row ("SQWE is a read/write bit") is not in lines 704-705.
- agrees mame 7 and 14, agrees-no: "at the rate set by RS3 to RS0" is not in the cited lines.
- agrees mame 8, agrees-no: "a zero in PIE blocks IRQ" is at line 573, which this closure does not cite.
- agrees dosbox-x 18, agrees-no: the read/write half of the row is not in line 355; the store is at line 359.

I applied one rule consistently for return and assignment closures: `return data` alone is agrees-no, an assignment from the named register alone is ok. A closure on a bare store for a "what the bit is for" row is ok.