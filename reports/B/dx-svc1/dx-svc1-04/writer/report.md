SLICE
dx-svc1-04 of lane dx-svc1: 28 `int31` entries, keys `0x31/0x02/0x11` through `0x31/0x06/0x03`.

WRITTEN
28 entries, all of the list:
`0x02/0x11`, `0x02/0x12`, `0x02/0x13`, `0x03/0x00`, `0x03/0x01`, `0x03/0x02`, `0x03/0x03`, `0x03/0x04`, `0x03/0x05`, `0x03/0x06`, `0x04/0x00`, `0x04/0x01`, `0x05/0x00`, `0x05/0x01`, `0x05/0x02`, `0x05/0x03`, `0x05/0x04`, `0x05/0x05`, `0x05/0x06`, `0x05/0x07`, `0x05/0x08`, `0x05/0x09`, `0x05/0x0A`, `0x05/0x0B`, `0x06/0x00`, `0x06/0x01`, `0x06/0x02`, `0x06/0x03`.
355 rows: 191 `doc`, 164 `dosbox-x` (136 `absent` notes, 28 `place` notes). The dictionary now holds 54 entries, the earlier slice's 26 kept intact.

NOT WRITTEN
None.

CHECK
- `int31`, `check --partial`: rc=0. `TOTAL entries 54, items 1048, open 0, faults 0`.
- `int31`, `check` without `--partial`: rc=0 (same totals). Files: `check-int31-partial.txt`, `check-int31-full.txt`.
- `rows review` of the 28 entries: `review-int31.txt` (rc=0).
- One read-only audit (`opt-postwork-auditor`, sonnet, one pass). Eight findings, all verified by reading the named lines, all fixed: the dropped hedge on `0x31/0x03/0x03` row 5; the "DPMI 1.0 and later" clause wrongly attached to CF in the error rows of the 0x03 and 0x05, 0x06 families; "handler vector" unsupported by the lines of `0x31/0x02/0x11`; a row 1 that quoted only the heading while stating a fact from an argument line (`0x31/0x05/0x0B`, and five more trimmed to their headings); "may change" against the source's "may affect the results"; two rows mixing advice with behaviour (split into `is` and `does`); four absent notes claiming a machine-wide absence rather than what the call does not do (the pageability claim was also false, since DOSBox-X implements 386 paging).

DOCUMENTS
Ralf Brown's list (`rbil61`), already in the document table. Nothing added, nothing missing, no `NEEDS-OCR`. The emulator's half rests on `src/cpu/callback.cpp` 197-200 (`default_handler`) and `src/ints/bios.cpp` 10151-10154 (the vector fill): INT 31h is not served, so every non-`is` row is `absent` and each entry carries one `place` note.

OLD ENTRY WRONG
None. The old entries' behaviour summaries agree with the lines; two are looser than the document ("extended memory" for the linear block of AX=0501h; "the region" for what AX=0602h relocks) but neither states a contradiction.

QUESTIONS
None. One friction worth knowing, not a rule I believe wrong: the 30-word limit forced the DPMI-1.0 qualifier into a second clause in the error rows, which is where the audit's finding 2 bit; the current wording ("in DPMI 1.0 and later AX holds the error code ...") fits and is exact.

CALLEES
None added, none changed. `dosbox-x:LOG` is already `none:log`; nothing else is called inside the cited body.

Times: `times.tsv` (start 1795459506, end 1795460379, about 14.5 minutes). Files in the slice folder: `counts.md`, `times.tsv`, `review-int31.txt`, the two check logs, `build.py` and `parts/` (the generator and one part per entry), and `int31.before.json` (the dictionary as it stood before my entries).