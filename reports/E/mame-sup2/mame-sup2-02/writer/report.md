SLICE
mame-sup2-02, lane mame-sup2, emulator mame.

WRITTEN
22 of 22 listed entries:
- upd1990a-commands: 0x0B, 0x0C, 0x0D, 0x0E, 0x0F
- z80sio-device: chip:device:z80sio
- z80sio, registers: RR0, RR1 and RR2 (read), WR0 to WR7 (write)
- z80sio-ports: 0x100..0x103 read and write, 0x110..0x113 read and write
- z80sio-commands: 0x00

NOT WRITTEN
None. The other seven Z80 SIO commands belong to the next slice, not to this one.

CHECK
`rows check` after the audit fixes, in the files in `pkg/knowledge_rows/` of the lane:
- upd1990a-commands: partial rc=0, full rc=0
- z80sio-device: partial rc=0, full rc=0
- z80sio: partial rc=0, full rc=0
- z80sio-ports: partial rc=0, full rc=0
- z80sio-commands: partial rc=0. Full rc=1: 47 official lines of the declared range are held by no entry (10634 onward). I wrote only command 0x00, so those are the next slice's.

Audit: one read-only `opt-postwork-auditor` (sonnet) over the `rows review` files.
- Fixed, checked by reading the lines:
  - RR1 row 4 had the residue-code columns backwards.
  - The WR3 hunt-mode note was wrong: `receive_enabled()` also enters hunt in sync mode, so I rewrote it.
  - WR1 row 14 now says only what the quoted lines say.
  - RR1 row 8 had lost its "when parity is enabled" hedge.
  - Several rows whose quotes ended mid-sentence now quote the full sentence.
  - The "RR0 0x40" in the WR0 note is replaced by the symbol name.
  - RR2 row 4 now cites the channel A return too.
  - The rows that close an `agrees` on a plain register store now say the bit is stored.
- Kept as is: 0x0C and 0x0E row 3 (the `nothing` over the TODO case).
- Not reached by the auditor: the lines it was not asked to re-read in the `agrees` blocks, which I did not re-verify.

DOCUMENTS
- Found and added to `knowledge_index/datasheets.json`: UM0081.raw.txt, the Zilog Z80 CPU Peripherals User Manual (UM008101-0601), class maker-guide, text layer.
  - I downloaded it from the web.archive.org copy of the zilog.com URL, because zilog.com returned 403. The row's `url` names the zilog.com address. I did not check the archive copy against the original.
  - PDF and capture are in `~/.local/state/scry/documents/`.
- NEEDS-OCR: none.
- The bitsavers SIO spec (Feb 1980) is OCR with scrambled register figures; I did not use it.
- Slice 03 (mame-sup2-03, the Z80 SCC) can use this table, as it holds the SIO document.

OLD ENTRY WRONG
I did not copy anything from the old dictionaries. The one real mismatch was in the document: the manual puts D5 as Wait/Ready on Receive/Transmit and D6 as the Wait/Ready function in its figure and later text, but one sentence says "Ready function is selected by D5". WR1 row 8 records that.

QUESTIONS
1. A closure `agrees` over a `state` line closes nothing, so any row whose effect lives in a function outside the entry's region has no cheap verdict. For RR0 (sync/hunt, underrun, break) I left those rows `is` and closed the state items with `unseen`, which stretches that reason. Rows blocked: RR0 19, 22, 25, 28, 30, 32, 34.
2. `rows check` accepts a doc line quoted by two rows of different entries only through `parent`/`elsewhere`, and the owner must hold the exact line. That forced `unseen` for the reset lines 1121, 1129 and 1130 in z80sio-device.
3. z80sio-commands: I declared the header range `10631-10681` so slice 03 can fill its own entries. If its writer does not update `official` for new lines, they will fault.

CALLEES
- Added: the log macros, accessors and libc functions as `none:*`. The helpers that write outward are `writes` (`out_txd_cb`, `out_rts_cb`, `out_dtr_cb`, `m_out_wrdy_cb`). The functions that have a region in z80sio are `open`, and the rest are `engine`. The full list is in `counts.md`.
- Changed: only `get_tx_empty`, from `engine` to `open`, a decision I made earlier in this same slice. No other slice's decision was touched.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup2/mame-sup2-02`: `review-*.txt` (five files), `counts.md`, `times.tsv`.