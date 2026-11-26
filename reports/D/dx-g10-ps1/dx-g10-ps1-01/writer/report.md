SLICE
dx-g10-ps1-01, dictionary `ps1_sound` (the IBM PS/1 audio adapter's ports 0x200-0x206), emulator dosbox-x.

WRITTEN
6 of 6 entries: `ps1:register:0x200`, `0x202`, `0x203`, `0x204`, `0x205`, `0x206`. 49 rows (29 `doc`, 20 `dosbox-x`), 74 quotes, 89 official lines declared and all owned. Nothing merged, so no `merged.tsv`.

NOT WRITTEN
None.

CHECK
`rows check --partial ps1_sound.json`: exit 0. `rows check ps1_sound.json` (whole dictionary): exit 0. Both after the audit fixes; every entry reports 0 open items and 0 faults (0x205 carries 2 `owed elsewhere`, the two engine calls).

DOCUMENTS
Found and used: IBM PS/1 Technical Reference, first edition, P/N 57F1970, maker-guide, text layer is an OCR (doubtful glyphs are quoted as printed: "Iatohed", "RIN0/RINO", "Bit O"). Byte-identical copies at ftp.oldskool.org (url) and ftp.infania.net (archive). PDF and `pdftotext -raw` 26.10.0 capture installed in `~/.local/state/scry/documents/`, row added to `pkg/knowledge_index/datasheets.json` with both digests. NEEDS-OCR: none.

OLD ENTRY WRONG
The old entries describe DOSBox-X, and every line I read confirms their emulator-side claims (0x200 read returns the last command, 0x204 falls to 0xFF, 0x205/0x206 return 0, 0x206 has no write handler). They are wrong as names of the document's registers: the document's 0x200 read is the ADC latch, 0x203 is the FIFO timer (read column "FIFO Timer", write "Timer Reload Value"), 0x204 is the almost-empty value plus Stick A X, 0x205 also reads Stick A Y, and 0x206 reads Stick B X. The document wins; the dictionary's names and rows follow it and the emulator's behaviour is recorded as notes. One old statement, "0x205 write feeds MAME sn76496 core", is right about the code but the call is through the engine, so that row is closed `unfollowed`, not `agrees`.

QUESTIONS
A check rule I think cuts a doc row short: an `agrees` closure must show every part of its row, so 0x202 bit 3 ("read only and reports FIFO full") could only be closed `agrees` on the status-building body if the sentence dropped "read only"; I dropped it from the row. Similarly 0x202 bit 4 keeps "read only" because its verdict is `differs`. Is the intent that a read-only half should be a separate `is` row, or that the `agrees` may cite the write path's silence beside the read body?

CALLEES
Added to `callees.json` (no existing decision changed): `dosbox-x:PS1SOUND_CalcStatus` -> `open` (its body is a region of 0x202); `dosbox-x:PIC_ActivateIRQ` -> `writes`; `dosbox-x:PS1DAC_Reset` -> `writes` (it writes the device registers the guest reads, not guest memory: a judgement, named here); `dosbox-x:FillUp` -> `engine`; `dosbox-x:write` -> `engine` (the MAME SN76496 core, listed in the header's `engine`).

Files in the slice folder: `review-ps1_sound.txt`, `counts.md`, `times.tsv`. The audit (one read-only `opt-postwork-auditor` pass) raised ten findings; nine stood and were fixed (the status-rebuild note, the 0x203 read row's subject, the 0x205 "write only" wording, one `absent` that was really `differs`, three citations that did not show their sentence, one doc row's write half, and one `agrees` whose sentence outran its lines); the tenth, that the 0x202 note on the calculation's return was redundant, was kept with quotes that now show the whole calculation.