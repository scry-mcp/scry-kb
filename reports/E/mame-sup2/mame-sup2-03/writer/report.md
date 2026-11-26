SLICE: mame-sup2-03 (lane mame-sup2), dictionaries z80sio-commands, z80scc-device, z80scc. Emulator: mame.

WRITTEN: 22 of 22.
- z80sio-commands: 0x08, 0x10, 0x18, 0x20, 0x28, 0x30, 0x38, 0x40, 0x80, 0xC0.
- z80scc-device: chip:device:z80scc.
- z80scc: WR0 to WR10 (0x00 to 0x0A, access write).
- Rows: 151 doc rows on `is`, 86 doc rows on other subjects, 21 MAME notes.
- Verdicts: 89 `agrees` closures (2 of them by doing nothing), 10 `unfollowed`, 11 `differs` notes, 8 `extra`, 2 `place`.
- The `agrees` on "WR<n> stores Dk" rows close on the store only. The cited line does not show that the store runs on a hardware reset.

NOT WRITTEN: none.

CHECK: `rows check --partial` exit code is 0 for z80sio-commands, z80scc-device and z80scc. It is also 0 for the six dictionaries of slice 02 (z80sio, z80sio-device, z80sio-ports and the three upd1990a ones), run again after my callee changes. A check without `--partial` also gives 0 for z80sio-commands and z80scc-device. I did not run the non-partial check on z80scc, which is still open for the registers after WR10.

DOCUMENTS:
- Found and added to the lane's table: `SCC-UserManual-1992.raw.txt`, Zilog's SCC user's manual of 1992, class maker-guide, from the bitsavers mirror at mirrorservice.org.
- Its text layer is an OCR of a scan (324 pages), so the capture runs columns together and drops figure and table glyphs. I flagged doubtful glyphs in the rows.
- The bitsavers.org URL answers 403 to curl, so I could not check it; it is listed as the archive URL.
- Zilog's own current manual (UM0109) answers 403 on zilog.com, and its Wayback copy arrives cut at 1 MiB. I did not use it.
- NEEDS-OCR: none.
- The 1992 manual comes from a bitsavers mirror, not from Zilog. The class "maker-guide" is my judgement, not something the table verifies.

OLD ENTRY WRONG:
- None of the old entries' lines contradicted the manual.
- The old dictionary had ids without access for the SCC registers; I used `z80scc:register:<key>:write`.

QUESTIONS:
- An `agrees` closure over a call through an indexed callback (`m_uart->m_out_wreq_cb[m_index](...)`) is refused as "no effect, only branch". An `unfollowed` over the same lines is also refused. WR1 row 5 (the request pin goes Low when the SCC is ready) had to become a `differs` note, because MAME also requires the transmitter to be enabled. Without that extra condition it would have been an `agrees`.
- The 12-line limit per quote blocks an `absent` note over any function longer than 12 lines. I made WR1 rows 3 and 4 (Wait/Request pin behaviour) `is` rows because the function is 22 lines. That leaves MAME's missing Wait function unrecorded.
- The callee table is name-only. A `set_dtr` call in `z80scc.cpp` resolves to the body owned by the SIO entry. I worked around it by holding the SCC bodies in my own entries.

CALLEES:
- Added:
  - `tx_setup`, `advance_rx_fifo`: engine.
  - `return_from_interrupt`, `update_rts`, `check_dma_request`: open.
  - `get_stop_bits`, `stop_bits_tostring`: none:accessor.
  - `m_out_wreq_cb`: writes.
- Changed, all three first set by slice 02:
  - `reset_ext_status`: engine to open.
  - `reset_interrupts`: engine to open.
  - `device_reset`: none to open. It is virtual, and MK68564's override is recorded as an `extra` note in 0x18.
- Header `engine` lists were extended in z80sio-commands and z80scc (details in `counts.md`).

Things the next slices need to know:
- The `z80scc` header `official` ranges cover only what I wrote. WR7' (5.2.9, lines 7082-7168) and WR11 onwards are not declared. I declared only line 7170 for WR8, because line 7169 carries the end of WR7' glued to WR8's heading.
- The manual's page-break and column-interleaved lines (for example 6255-6265, which belong to the read registers) are left out of the declared ranges.
- The z80scc-commands dictionary can quote the same lines as my WR0 and WR9 entries; the check allows overlap across dictionaries.
- I did not use SCC commands as separate entries. Only the SIO commands are split out.

AUDIT: three read-only `opt-postwork-auditor` agents (sonnet) split the one audit by entry range. I verified each finding against the lines and fixed what stood: hedges dropped in WR10 rows, tails of WR9 quotes, case labels added to the SIO CRC rows, the enum values added for the bits-per-character and clock-rate rows. I kept two `extra` notes that the auditor thought overlapped an official row, because they add something the row does not say. I did not run a second audit pass.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup2/mame-sup2-03/`:
- `review-z80sio-commands.txt`
- `review-z80scc-device.txt`
- `review-z80scc.txt`
- `counts.md`
- `times.tsv`
- `check-<dictionary>.txt`

My helper scripts and the builders for each entry are in `writer/`.