SLICE
dx-g8-vother-01, lane dx-g8-vother, dictionary `vother` (kind `register`, DOSBox-X only). Files: `dx-g8-vother/pkg/knowledge_rows/vother.json`, `callees.json`, `dx-g8-vother/pkg/knowledge_index/datasheets.json`; slice folder holds `review-vother.txt`, `counts.md`, `times.tsv`.

WRITTEN
28 of 28: vother:register:0x3B0, 0x3B1, 0x3B2, 0x3B3, 0x3B4, 0x3B5, 0x3B6, 0x3B7, 0x3B8, 0x3BA, 0x3BF, 0x3DB, 0x3DC, 0x3D0, 0x3D1, 0x3D2, 0x3D3, 0x3D4, 0x3D5, 0x3D6, 0x3D7, 0x3D8, 0x3D9, 0x3DD, 0x3DE, 0x3DF, 0x188, 0x3DA. Official source: 0x3B4, 0x3B5 (IBM PS/2 Video Subsystems), 0x3D8, 0x3D9 (Tandy 1000 SL). The other 24 are `source: emulator` with the header's five `searched` places. No `merged.tsv`: no listed key needed a ranged entry.

NOT WRITTEN
None.

CHECK
`rows check --partial` on vother.json: exit 0 (28 entries, 665 items, 0 open, 0 faults; official lines 46, all owned). `rows review`: exit 0. Audit: `opt-postwork-auditor` (sonnet) read all 28 entries and returned two findings; both verified by reading the code and fixed. (1) The `differs` note on 0x3B4 row 3 was false: the index write masks to five bits, so bits 7-5 read 0, which agrees with the document; the row was removed and 67-69 closed `agrees` row 3. (2) The `agrees` on 0x3D8 row 4 cited 719-721, which never touch bit 5; the blink is `VGA_SetBlinking(val & 0x20)` at 748, so the verdict now cites 748 and an effect in that helper's body.

DOCUMENTS
Found and added to the lane's table: `IBM-VideoSubsystems-42G2193.raw.txt` (IBM PS/2 Hardware Interface Technical Reference, Video Subsystems, Sep 1992) and `Tandy1000SL-Technical-Reference.raw.txt` (Tandy 1000 SL Technical Reference Manual); both rows copied from other lanes and verified by the capture's SHA-256. No capture downloaded by this slice. Missing: no maker document for the Hercules mode/enable/status registers (03B8, 03BF, 03BA), the light-pen latch (03DB, 03DC), the Amstrad and Olivetti registers (03DD-03DF), the 3270 PC status (0188) or the CRTC mirror addresses; searched MAME's tree, IBM's guide, bitsavers (403 from this host), archive.org (later Hercules display cards only) and a web search (third-party summaries and clone datasheets only). NEEDS-OCR: none.

OLD ENTRY WRONG
No old dictionary file existed at the path given, so nothing to contradict. `candidates.md` verified at every line used. Its pointer is incomplete in two places the lines show: the port 0x3DE carries the Olivetti OGC control byte as well as the Amstrad read plane (766-776), and the data port at 0x3B5/0x3D5 also serves the Hercules InColor and HGC+ registers at indexes 0x14-0x1C (152-237), which the 0x3B5 entry records.

QUESTIONS
1. A region with `case` on a function whose `switch` is on a parameter (`switch (port)`) is INVALID ("lists nothing"), so write_cga, write_hercules and write_lightpen can only be given whole. For a dictionary keyed by port this forces the whole handler into one entry and makes every mirror entry repeat it or use line regions. Is `case` on a parameter switch meant to work?
2. An `agrees` cannot cite a call to an `engine` callee even when that call is the row's entire effect (bit 5 → `VGA_SetBlinking`). I followed the body with `open`, which means one decision added and changed by this same session. Should a call to an engine callee count as an effect when the callee table names it and the row is about what it does?
3. Three `state` items (vga_other.cpp 963, 1027, 1037) are written by the Tandy handlers that belong to another dictionary in another package, so `parent` cannot name them; they are closed `unseen` with that reason. Is `unseen` the intended reason for a `state` item whose writer is another package's dictionary?

CALLEES
27 decisions added: 20 `engine`, 6 `open` (write_cga, write_crtc_data_other, write_cga_color_select, read_crtc_data_other, read_crtc_index_other, VGA_SetBlinking), 1 `none:libc` (fmod). One changed: VGA_SetBlinking, from `engine` to `open`, by this session after the audit; no pre-existing decision was altered.