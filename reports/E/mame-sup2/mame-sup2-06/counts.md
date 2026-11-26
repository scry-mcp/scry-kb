# Slice mame-sup2-06: counts

Entries written: 9 of 9 listed. Entries not written: none.

The file `z80scc-commands.json` already held seven entries of slice mame-sup2-05; the nine of
this list were appended, and none of the earlier seven was touched (checked by comparing the
whole entry objects before and after). The header changed: `title`, `covers` (now naming the
WR9 reset commands), the `official` ranges gained 6417-6478 (line by line, the WR0 command text)
and 7188-7209, the `engine` list gained `reset`, and the dictionary gained one `closed` entry
(7188-7197, `elsewhere`, owner `z80scc:register:0x09:write`), because those lines of the WR9
section are the register entry's.

Entries written: 0x118, 0x120, 0x128, 0x130, 0x138, 0x200..0x23F, 0x240..0x27F, 0x280..0x2BF,
0x2C0..0x2FF.

Rows by party (27 rows):
- doc, on is: 10
- doc, on write: 11
- mame notes: 6 (absent 1, differs 2, extra 3)

Verdicts by class:
- agrees closures: 7 (one of them `nothing`, the WR9 Null command)
- unfollowed closures: 4 (the two channel resets, and the two branches of the hardware reset)
- note differs: 2 (WR0 Error Reset: the command does not reset the RR1 error bits; WR0 Enable
  Interrupt on Next Rx Character: a character already in the FIFO raises no interrupt)
- note absent: 1 (WR0 Send Abort)
- note extra: 3 (RR3 clearing on Reset Tx Interrupt Pending; the whole interrupt-state entry
  zeroed on Reset Highest IUS; the Receive interrupt re-checked after it)

Callees added to `callees.json` (2 decisions, none changed):
- `mame:m_rx_fifo_rp_step` -> `writes` (it steps the receive FIFO read pointer and clears the
  RR0 char-available flag)
- `mame:check_receive_interrupt` -> `writes` (it triggers the receive interrupt and clears the
  first-character flag)

Header `engine` list gained `reset`, which lets `m_uart->reset()` and `m_chanX->reset()` close as
the engine's, as the global decision `mame:reset -> engine` already says; no callee decision was
changed.

Documents: none found or added; `SCC-UserManual-1992.raw.txt` was already in the lane's
document table (class maker-guide, text ocr, pdftotext -raw). No NEEDS-OCR. OCR glyphs handled
in the rows: "SOLC" for SDLC (said in the row), "O" for 0 (the WR9 Null code printed OO, said in
the row), "cornmand"/"preyents" in the WR0 command text. The Reset Highest IUS code is printed
(110) at 6473 where the entry's key is 111; the row says both, and the doubt is in this report.

The single read-only audit returned eight findings; seven were fixed (this file's rows and
nothing else): the priority-code claim on Reset Highest IUS, the doubtful-glyph claim, the
"already stored character" half of Enable Interrupt on Next Rx, the re-evaluation clause quoted
past its lines, the "character still waiting" clause, the six `is` rows that named a bit field
their lines do not name, and the SDLC/SOLC note. The eighth (the single `m_tx_int_disarm` store
as the whole verdict) was met by adding regions on `tra_complete`'s test (1250) and re-arm
(1265) so the verdict cites the prevention's test and its end.
