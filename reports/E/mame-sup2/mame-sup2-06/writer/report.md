SLICE: mame-sup2-06, dictionary `z80scc-commands` (9 listed keys, all written)

WRITTEN: 9 entries — `z80scc:command:0x118`, `0x120`, `0x128`, `0x130`, `0x138`, `0x200..0x23F`, `0x240..0x27F`, `0x280..0x2BF`, `0x2C0..0x2FF`. 27 rows (21 of the document, 6 of MAME). Header: `title` and `covers` extended to WR9, `official` ranges gained 6417-6478 and 7188-7209, `engine` gained `reset`, one dictionary-level `closed` (7188-7197, `elsewhere`, owner `z80scc:register:0x09:write`). The seven entries slice 05 wrote are unchanged, verified by comparing whole entry objects against a backup taken before the first edit.

NOT WRITTEN: none.

CHECK: `rows check --partial z80scc-commands.json` rc=0; `rows check z80scc-commands.json` (whole) rc=0. All eleven dictionaries of the lane's `pkg/knowledge_rows` re-checked after my callee-table edit: all rc=0.

DOCUMENTS: none found or added. `SCC-UserManual-1992.raw.txt` was already in the lane's table (maker-guide, OCR, pdftotext -raw). No NEEDS-OCR. The scan prints `SOLC` for SDLC, `O` for zero, and `(110)` for Reset Highest IUS at 6473; the first two are said in the rows, and the third is noted in the report below.

OLD ENTRY WRONG: nothing. The old dictionary's nine entries are emulator notes and every one of them holds against the source; the one thing they do not say is that the Reset Highest IUS code is 111 (the scan prints 110 at 6473, the figure's list makes it the seventh code), which the entry's key already carries.

QUESTIONS: the WR9 reset-command paragraph (7188-7209) is quoted as the document rows of both `z80scc:register:0x09:write` (written by an earlier slice) and this dictionary's four new entries. `rows check` accepts it per file and the WR0 command text already has the same shape (line 6417 in two dictionaries), but the amendment's "a line belongs to one entry, others use `links`" reads as forbidding it across files. If one of the two must give way, the register entry should keep 7188-7197 (the bit layout) and the command entries 7198-7209 (the four commands).

CALLEES: added `mame:m_rx_fifo_rp_step -> writes` and `mame:check_receive_interrupt -> writes`; changed none. The dictionary's header `engine` list gained `reset`, which the existing global decision `mame:reset -> engine` already stated; this is what closes `m_uart->reset()` and `m_chanX->reset()` as the engine's.