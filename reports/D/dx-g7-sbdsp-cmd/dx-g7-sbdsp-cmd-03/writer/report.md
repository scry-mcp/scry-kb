SLICE
dx-g7-sbdsp-cmd-03, lane `dx-g7-sbdsp-cmd`, dictionary `sblaster-commands` (kind `command`, emulator `dosbox-x`). Slices 01 and 02's 56 entries are untouched.

WRITTEN
9 of 9 listed: 0x20, 0x37, 0x50, 0x58, 0x6E, 0x88, 0xE6, 0xF9, 0xFA. 43 rows: 9 `doc` (5 `is`, 2 `write`, 2 `when`) and 34 `dosbox-x` (13 `is`, 14 `when`, 7 `write`). Verdicts on the 4 non-`is` doc rows: `agrees` 2, `differs` 3. Closures: see-also 4, version 2, structure 9, decode 9, agrees 2. Two names shortened to the 24-character limit: 0x20 and 0x37.

NOT WRITTEN
None.

CHECK
`sblaster-commands` (whole dictionary, 65 entries, 1005 items): `rows check --partial` rc=0, open 0, faults 0 (last line: `TOTAL entries 65, items 1005, open 0, faults 0`). The same command over my nine alone: rc=0. Output kept in `check-sblaster-commands.txt`.

DOCUMENTS
None added, none downloaded, no NEEDS-OCR. The official source is `SBHWPG.raw.txt` (Creative Labs Sound Blaster series hardware programming guide, `maker-guide`, text layer), already in the lane's table from slice 01. Added two declared official ranges to the header: 2341-2350 (command 20h) and 2419-2428 (command 37h); the availability digits of both sections are fused with a page footer (2351, 2429), so those lines stay outside the declared model. The guide documents no command above E1h, so 0x50, 0x58, 0x6E, 0x88, 0xE6, 0xF9 and 0xFA are `source: emulator` with `searched`; that `searched` text is carried unchanged from the lane's earlier emulator-only entries and was not re-run in this slice.

OLD ENTRY WRONG
The `entries.tsv` has no old-dictionary path (fifth column empty), so there is no old entry to contradict. The local model's `candidates.md` was verified line by line and every handler line it names is correct (2563, 2570, 2581, 2585, 2592, 2629, 2635, 2642, 2650). Two of its names exceed the 24-character header limit and were shortened; that is the only departure from the list.

QUESTIONS
1. The `agrees` on a write row that says "no parameter byte" cannot be made to show its row. `rows check` requires an `agrees` place to close a listed item and hold an effect; the emulator's byte count lives only in the `DSP_cmd_len_*` tables, and closing over the table line (0x20 row 2, line 185; 0x37 row 2, line 186) fails with `its lines hold no effect`, while closing over the dispatch (1862-1873) fails with `closes no listed item`. Rows blocked: `sblaster:command:0x20` row 2 and `sblaster:command:0x37` row 2. They keep the lane's precedent (slice 02's 0x34 row 2 cites its case body the same way); letting a `const` table line count for a write row, or letting the dispatch count, would close it. The read-only audit flagged both.

CALLEES
Three decisions added to `pkg/knowledge_rows/callees.json`, all `none:accessor`: `MIC_IsAvailable`, `MIC_GetDirectADCSample`, `MPU401_GetIRQ`. None changed.

Artefacts in the slice folder: `review-mine.txt` (the nine entries), `review-sblaster-commands.txt` (whole dictionary), `counts.md` (with the audit's five findings and what was done to each), `times.tsv`, `check-sblaster-commands.txt`, and the build inputs `add.py`, `draft-0x20-0x37.json`, `draft-emulator.json`.