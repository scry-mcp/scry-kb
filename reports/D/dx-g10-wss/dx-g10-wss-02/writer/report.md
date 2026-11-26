SLICE
dx-g10-wss-02, lane dx-g10-wss, dictionary `wss` (Windows Sound System / CS4231 codec), entries 0x1C-0x1F.

WRITTEN
4 entries: `wss:register:0x1C` (Capture data format), `wss:register:0x1D` (Reserved register 4), `wss:register:0x1E` (Capture upper base), `wss:register:0x1F` (Capture lower base). 13 `doc` rows and 6 dosbox-x notes; every non-`is` doc row carries one verdict class (3 `agrees` rows, 5 closure places; 6 `differs` notes; no `absent`, `unfollowed` or `extra`).

NOT WRITTEN
None.

CHECK
- `wss`: `rows check --partial` exit 0.
- `wss`: `rows check` exit 0. TOTAL entries 29, items 1126, open 0, faults 0.

DOCUMENTS
- Used: `CS4231A.raw.txt`, already in the document table (Crystal Semiconductor CS4231A datasheet, `maker-datasheet`, text `layer`, `pdftotext -raw`). Nothing added, nothing missing, no NEEDS-OCR.
- Header: added to `official` for `CS4231A.raw.txt` the ranges `3078-3095`, `3098-3103`, `3105-3110`, `3115-3126`. The four "initial state after reset" lines stay undeclared, matching how the earlier slices left every such line out. No other header field changed, and no pre-existing entry was altered.

OLD ENTRY WRONG
The slice has no old dictionary (`entries.tsv` names none). The local model's `candidates.md` does not match the document: it names 0x1D "Play frequency (CS4231_PLAYFREQ)" and 0x1E/0x1F "Record count high/low". The datasheet gives I29 as RESERVED and I30/I31 as Capture Upper/Lower Base Count; the DOSBox-X defines `RECCNTM`/`RECCNTL` are stored as-is and used for nothing. The lines won; the entries follow the datasheet.

QUESTIONS
No rule of the check is wrong here. Two residual notes:
- 0x1D row 2 is `state: undetermined` because the datasheet's only lines for I29 are the "res" bit stub; its read value rests on that plus the state flag, not on a line that says "read".
- 0x1D row 3 ("a write sets I29's eight bits") takes its direction from the register-map stub, the same construction the existing 0x16 and 0x1B entries use. I kept it for consistency with them.

CALLEES
None added or changed.

NOTES
The closing audit (opt-postwork-auditor, sonnet) returned 5 findings; I verified each against the sources and fixed what stood: the two `is` rows now also quote the prose that says "upper/lower byte" and "16-bit"; I29's read row became `state: undetermined` with a sentence confined to its lines; the emulator note names the register in hex (0x08); and the `differs` on 0x1C row 2 now states the agreeing frequency half. One fact the entries do not carry, because nothing owes it: DOSBox-X's `Reset` sets 0x1D to 0x80 (`cs4231.cpp:244`). Files written in the slice folder: `review-wss.txt`, `counts.md`, `times.tsv`.