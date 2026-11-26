**SLICE** — dx-d2-03: the vector entries 0x2C to 0x3F of lane dx-d2, dictionary `vectors`, official source Ralf Brown's Interrupt List (release 61), emulator DOSBox-X, written into `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d2/pkg/knowledge_rows/vectors.json`.

**WRITTEN** — 20 entries: `ibm-pc:vector:0x2C`, `0x2D`, `0x2E`, `0x2F`, `0x30`, `0x31`, `0x32`, `0x33`, `0x34`, `0x35`, `0x36`, `0x37`, `0x38`, `0x39`, `0x3A`, `0x3B`, `0x3C`, `0x3D`, `0x3E`, `0x3F`. 48 `doc` rows and 25 DOSBox-X rows (18 `place`, 4 `differs`, 3 `absent`); verdicts on the eleven `does` rows are 4 `agrees`, 4 `differs`, 3 `absent`. No entry of the 44 already in the file was changed; only `title` and `covers` were widened to 3F.

**NOT WRITTEN** — none.

**CHECK** — `rows check vectors.json` rc=0 (64 entries, items 1092, open 0, faults 0); `rows check --partial vectors.json` rc=0 (same totals). The dictionary is whole through 3F.

**DOCUMENTS** — none found, none added, none missing, no NEEDS-OCR. The official document is the list, already in the table; nothing downloaded.

**OLD ENTRY WRONG** — the dictionary's own `title` and `covers` still said "INT 00h to INT 2Bh" while the file now covers 3F; both were updated. The listed name of 0x32 ("VIRUS - Tiny Viruses") is its chapter title, while OVERVIEW.LST line 57 says "(no special use)"; the entry states both and does not pick one. The listed name of 0x30 ("(NOT A VECTOR!) - DOS") is consistent with the lines. No other disagreement between the listed names and the lines.

**QUESTIONS** — none.

**CALLEES** — none added, none changed.

Files in the slice folder: `review-vectors.txt`, `review-slice.txt`, `counts.md`, `times.tsv`, plus `build_entries.py` (the writer that merged the entries) and `vectors.before.json` (the dictionary before this slice's merge). The read-only audit returned twelve findings; all were verified against the pinned lines and fixed, and `counts.md` records each one.