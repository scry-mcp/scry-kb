**SLICE**
mame-cpu-02, lane mame-cpu. Dictionaries touched: `m68000-vectors`, `m6809-vectors`, `v30-vectors`, in `pkg/knowledge_rows`. Emulator: mame. Files are in the slice folder.

**WRITTEN**
22 of 22.
- `m6809-vectors`: 0xFFF2, 0xFFF4, 0xFFF6, 0xFFF8, 0xFFFA, 0xFFFC, 0xFFFE.
- `v30-vectors`: 0, 1, 2, 4, 5.
- `m68000-vectors`: 38 to 47. These are `source: emulator`, notes only, in the same form as slice 01's entries 33 to 37.

**NOT WRITTEN**
None.

**CHECK**
`rows check --partial` exits 0 for all three. `rows check` without `--partial` also exits 0 for all three, and its output is saved beside the others.
- `m68000-vectors`: 34 entries, 622 items, 0 faults.
- `m6809-vectors`: 7 entries, 722 items, 0 faults.
- `v30-vectors`: 5 entries, 272 items, 0 faults.

The audit (two `opt-postwork-auditor` runs, model sonnet) returned 25 findings. I fixed them in the sentences and in the cited lines of the m6809 and v30 rows and the m68000 notes, then re-ran every check. I did not run a closing pass of a different class.

Three of the findings I did not fix:
- The 0016 reading of DPR in the 6809 reset entry: it stays and is flagged in the row.
- The polarity of "low level on IRQ": MAME only stores the line state, and the manual's polarity cannot be shown from the code.
- The "rounded off" quotient sentences in the V30 divide rows: they are `is` rows with no verdict.

**DOCUMENTS**
- Found and added to `pkg/knowledge_index/datasheets.json`, with the PDF and capture kept in `~/.local/state/scry/documents/`:
  - Motorola MC6809-MC6809E Programming Manual (`MC6809PM.raw.txt`).
  - NEC V20/V30 User's Manual, October 1986 (`V20V30UM.raw.txt`).
  - Both have an OCR text layer, class maker-guide.
- NEEDS-OCR: none.
- Declared official ranges leave out:
  - M6809: the reserved FFF0 row, the Section 3 prose and the Section 1.11 text.
  - V30: Table 6-1 and Figure 6-1, whose columns the capture scrambles. The vector facts come from the instruction and signal text instead.
  - V30: vector 3, BRK imm8, INT.

**OLD ENTRY WRONG**
No contradiction with the old dictionaries: I did not use them as a source. Three findings against other work:
- On the V30, MAME raises the single-step trap only from POPF/IRET (`i_popf`, called by `i_iret`), not after every instruction while the break flag is set. I wrote row 3 of `v30:vector:1` as `agrees`, since the manual says the flag can only be set by restoring the PSW.
- On the 6809, MAME's NMI is accepted only after the first load of S (`m_lds_encountered`, which reset clears). An edge before that is not latched, and EXG into S does not unblock it. These are two `differs` notes on `m6809:vector:0xFFFC`.
- Slice 01's entries 33 to 37 still say "as the vector offset" about `m_ftu`. The auditor found that line 93963 does not show that purpose, so I dropped the phrase from my 38 to 47. I left theirs untouched.

**QUESTIONS**
- A ranged vector key such as `38..47` is refused: `keys.py` lists `RANGED` as memory, register and command only. The mandate asks for a ranged entry for the TRAP vectors. This blocks `m68000:vector:38..47`, so I wrote ten single entries, as slice 01 did for 33 to 37.
- The same limit forces `source: emulator` on those ten, although the manual does speak of them in one row, owned by entry 32. A line can belong to one entry only, so they cannot hold `doc` rows.
- A negation about interrupts ("does not mask the normal and fast interrupts") has no `nothing` form, because that form needs a body with no store at all. I closed it with `agrees` over the whole SOFTWARE_INTERRUPT and INTERRUPT_VECTOR bodies. This is the `agrees` closure on row 6 of `m6809:vector:0xFFF2`; the same closure is on `0xFFF4`.
- Row text over 30 words is rejected, which forced splitting several multi-register rows.

**CALLEES**
Added, with no existing decision changed (the full list is in `counts.md`):
- M6809: `write_memory` writes; `set_ea`, `set_regop16`, `entire_state_registers`, `read_vector`, `reset_state`, `get_pending_interrupt` open; the debugger hook, dummy bus cycles, `nop`, `eat_remaining`, `m_vector_read_func` and `standard_irq_callback` engine; two accessors.
- V30: `nec_interrupt`, `nec_trap`, `i_pushf`, `i_popf` open; `PUSH`, `POP`, `ExpandFlags`, `write_mem_word` writes; the `Sreg`, `Wreg`, `PC`, `OF`, `CompressFlags` macros, the clock macros, `fetchop` and `logerror` as none or engine.