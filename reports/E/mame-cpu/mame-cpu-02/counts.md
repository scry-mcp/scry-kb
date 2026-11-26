# mame-cpu-02 counts

Entries written: 22 of 22.
- m6809-vectors: 0xFFF2, 0xFFF4, 0xFFF6, 0xFFF8, 0xFFFA, 0xFFFC, 0xFFFE (7)
- v30-vectors: 0, 1, 2, 4, 5 (5)
- m68000-vectors: 38 to 47 (10, notes only, `source: emulator`, same form as the TRAP entries 33 to 37 of slice 01)
Not written: none.

Rows by party (my entries only):
- m6809-vectors: doc 67, mame 32 (dosbox-x not declared)
- v30-vectors: doc 40, mame 12
- m68000-vectors: doc 0, mame 20

Doc rows by subject: m6809 does 34, is 27, when 6; v30 does 15, is 16, when 9.
MAME notes by vs: m6809 place 7, differs 9, extra 16; v30 place 7, extra 5; m68000 place 10, extra 10.

Verdicts on doc rows (mame): agrees 55 rows (31 m6809, 24 v30; 176 closure places), differs 9 (all m6809: seven vector reads through a bindable callback, two on the NMI block after reset), absent 0, unfollowed 0.
Other closures: m6809 key 13, layout 9, parent 1; v30 key 2, layout 5, log 1.

Callees added to pkg/knowledge_rows/callees.json (none changed):
write_memory writes, set_ea open, set_regop16 open, entire_state_registers open, read_vector open, reset_state open, get_pending_interrupt open, debugger_exception_hook engine, dummy_vma engine, dummy_read_opcode_arg engine, nop engine, eat_remaining engine, read_memory none:accessor, regop16 none:accessor, m_vector_read_func engine, standard_irq_callback engine,
nec_interrupt open, nec_trap open, i_pushf open, i_popf open, PUSH writes, POP writes, ExpandFlags writes, write_mem_word writes, CompressFlags none:macro, read_mem_word none:accessor, Sreg none:macro, Wreg none:macro, PC none:macro, OF none:macro, CHANGE_PC engine, CLK engine, CLKS engine, CLKM engine, CLKW engine, fetchop none:accessor, logerror none:log.

Documents found (PDF and capture in ~/.local/state/scry/documents/, rows added to pkg/knowledge_index/datasheets.json):
- MC6809PM.raw.txt: Motorola MC6809-MC6809E 8-bit microprocessor programming manual, class maker-guide, OCR text layer.
- V20V30UM.raw.txt: NEC uPD70108 (V20) and uPD70116 (V30) user's manual, October 1986, class maker-guide, OCR text layer.
- MC68000UM.raw.txt was already there (slice 01).
Missing: none. NEEDS-OCR: none.

Official lines left undeclared on purpose: m6809 Table 3-1 row for the reserved FFF0 vector, the Section 3 prose and Section 1.11 text (the appendix pages carry the same facts); v30 Table 6-1 and Figure 6-1 (the capture scrambles their columns), the vector 3 and BRK imm8 pages, the INT input.
