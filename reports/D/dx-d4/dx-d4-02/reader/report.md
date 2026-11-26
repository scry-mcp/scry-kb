SLICE dx-d4-02: rows read 137, closures read 15 (plus 11 see-also/structure closures, which carry no verdict). Verdicts: ok 106, over 43, wrong 1, vs 1, agrees-no 1.

Note on the dominant pattern: 35 of the 43 `over` rows are the same reach. A note says "a read/write of 0xNN gives 0xFF / stores nothing" and cites only the generic IO_ReadBlocked / IO_WriteBlocked body (plus the truncating read). Those lines show the fallback, not that the named port has no handler; the port-specific premise is nowhere in the entry. I read around and the premise is true for every one of them (no `Install` at any of those ports on the IBM PC; the only 0x73/0x75 installs are PC-98, the only 0x92 install is gated by a default-on option, 0xE9 has an optional Bochs write handler off by default), so the fix is a wider quote or a declared search, not a corrected fact. The remaining 8 `over` are summary rows that quote only the block header and put the detail in a sibling row's quote.

Non-ok lines:

ports	ibm-pc:port:0x72..0x75	R	over	names 0072h-0075h as unclaimed and no cited line shows it; 58-60,533 are the general blocked read (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0x72h-0x75h for IBM PC)
ports	ibm-pc:port:0x72..0x75	S	over	no cited line shows 0072h-0075h unanswered; 62-66 is only the fallback body (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports for IBM PC)
ports	ibm-pc:port:0x74..0x76	R	over	names 0074h-0076h as unclaimed and 58-60,533 do not show it (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0x74h-0x76h)
ports	ibm-pc:port:0x74..0x76	S	over	0074h-0075h unanswered is not in 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0x74..0x76	T	over	0076h unanswered is not in 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 0076h)
ports	ibm-pc:port:0x78..0x7F	R	over	0078h-007Fh unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at those ports)
ports	ibm-pc:port:0x78..0x7F	S	over	0078h-007Fh unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0x7C..0x7D	R	over	007Ch-007Dh unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at those ports)
ports	ibm-pc:port:0x7C..0x7D	S	over	007Ch-007Dh unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0x84	R	over	0084h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0084h)
ports	ibm-pc:port:0x84	S	over	0084h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 0084h)
ports	ibm-pc:port:0x85..0x86	R	over	0085h-0086h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0085h-0086h)
ports	ibm-pc:port:0x85..0x86	S	vs	absent names row 1, an is row whose ?W ??? leaves the write effect open, so there is no behaviour to fail and the class is extra
ports	ibm-pc:port:0x90..0x9F	Q	over	0090h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0090h)
ports	ibm-pc:port:0x90..0x9F	R	over	0091h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 0091h)
ports	ibm-pc:port:0x90..0x9F	S	over	0094h-009Fh unclaimed is not shown by 58-60,533; 'other than 0092h' is outside the range and 0093h is left uncovered (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239)
ports	ibm-pc:port:0x90..0x9F	T	over	0094h/0096h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0x90..0x9F	U	over	0090h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 0090h)
ports	ibm-pc:port:0x90..0x9F	V	over	0091h,0095h-009Fh unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0xA0..0xAF	5	over	8395 says 'except for OCW1' and the sentence drops the exception (row 6 holds the OCW1 bits)
ports	ibm-pc:port:0xA0..0xAF	6	wrong	8400/8401 give bits 6 and 5 as the IRQ14/IRQ13 mask bits and only 7,3,2 as reserved, so 'reserved or fixed' contradicts the lines
ports	ibm-pc:port:0xA0..0xAF	U	over	00A2h-00AFh unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at those ports)
ports	ibm-pc:port:0xA0..0xAF	V	over	00A2h-00AFh unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0xA8..0xA9	1	over	row 1 quotes only 8424; the index and data pair is in 8427-8428 (true around: rbil61:PORTS.A 8427-8428)
ports	ibm-pc:port:0xA8..0xA9	R	over	00A9h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 00A8h-00A9h)
ports	ibm-pc:port:0xA8..0xA9	S	over	00A8h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 00A8h-00A9h)
ports	ibm-pc:port:0xA8..0xA9	T	over	00A9h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 00A8h-00A9h)
ports	ibm-pc:port:0xA8..0xAC	1	over	row 1 quotes only 9106; the index and two data ports are 9109-9111 (true around: rbil61:PORTS.A 9109-9111)
ports	ibm-pc:port:0xA8..0xAC	R	over	00A9h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 00A8h-00ACh)
ports	ibm-pc:port:0xA8..0xAC	S	over	00ACh unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 00A8h-00ACh)
ports	ibm-pc:port:0xA8..0xAC	T	over	00A8h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 00A8h-00ACh)
ports	ibm-pc:port:0xA8..0xAC	U	over	00A9h/00ACh unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 00A8h-00ACh)
ports	ibm-pc:port:0xB0..0xBF	R	over	00B0h-00BFh unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at those ports)
ports	ibm-pc:port:0xB0..0xBF	S	over	00B0h-00BFh unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at those ports)
ports	ibm-pc:port:0xC0..0xDF	1	over	row 1 quotes only 9394; 'channels 4-7' is in 9396-9403 (true around: rbil61:PORTS.A 9396-9403)
ports	ibm-pc:port:0xC0..0xDF	P	over	the range 00C0h-00DEh needs the loop header, which 756-759 do not quote (true around: dosbox-x:src/hardware/dma.cpp 746-747)
ports	ibm-pc:port:0xC0..0xDF	X	over	00C1h-00DFh odd needs the loop bounds at dma.cpp 746 and the routing at iohandler.cpp 239, neither cited
ports	ibm-pc:port:0xC0..0xDF	Y	over	odd ports need the loop bounds at dma.cpp 746 and the routing at iohandler.cpp 298, neither cited
ports	ibm-pc:port:0xC0..0xDF	agrees dosbox-x 4	agrees-no	the cited body also clears each channel's terminal count on read (dma.cpp:394), which row 4 (9405) does not say
ports	ibm-pc:port:0xE0..0xE1	1	over	row 1 quotes only 9508; the index and data pair is 9510-9511 (true around: rbil61:PORTS.A 9510-9511)
ports	ibm-pc:port:0xE0..0xE1	R	over	00E1h unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 00E0h-00E1h)
ports	ibm-pc:port:0xE0..0xE1	S	over	00E0h unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 00E0h-00E1h)
ports	ibm-pc:port:0xE0..0xE7	R	over	the listed ports being unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at 00E0h-00E7h)
ports	ibm-pc:port:0xE0..0xE7	S	over	the listed ports being unclaimed is not shown by 62-66 (true around: dosbox-x:src/hardware/iohandler.cpp 298; no Install at 00E0h-00E7h)
ports	ibm-pc:port:0xE0..0xEF	R	over	00E0h-00EFh unclaimed is not shown by 58-60,533 (true around: dosbox-x:src/hardware/iohandler.cpp 183-184,239; no Install at those ports)
ports	ibm-pc:port:0xE0..0xEF	S	over	00E0h-00EFh unclaimed is not shown by 62-66; 00E9h has an optional Bochs write handler off by default (dosbox-x:src/ints/bios.cpp 10113) (true around: dosbox-x:src/hardware/iohandler.cpp 298)

Files written: `reader/reader.tsv` (152 lines) and `reader/times.tsv` (start 1795556490, end 1795557056).