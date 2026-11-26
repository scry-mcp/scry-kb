SLICE: dx-g9-gameport, slice dx-g9-gameport-01. One dictionary, `gameport`; one entry, `gameport:register:0x201`. Files written: the dictionary under `pkg/knowledge_rows/gameport.json`; in the slice folder `review-gameport.txt`, `counts.md`, `times.tsv`; the document row under `pkg/knowledge_index/datasheets.json`.

WRITTEN: 1 of 1, `gameport:register:0x201` (14 rows: 11 doc, 3 dosbox-x; 23 quotes; 135 coverage items, all closed).

NOT WRITTEN: none.

CHECK:
- `gameport` — `rows check --partial` exit 0; plain `rows check` also exit 0 (open 0, faults 0; official lines 61, all owned by the entry).
- The read-only audit (opt-postwork-auditor, sonnet) found three defects and all three stood on reading: row 6's agrees cited only `return ret` with no port; row 10's agrees cited the counters but not the `Install` at 0x201; row 13 stated 24.2 us and 11 ns/ohm and "the default" with neither the constants nor the default's file quoted. Fixed by citing the handler installs and the `#define`s, adding the constants as a region, and dropping the claim about which mode is the default (its evidence is in `src/dosbox.cpp`, which no region covers).

DOCUMENTS: found and added IBM Personal Computer XT Technical Reference (1502237), https://archive.org/details/IBMPCXTTechnicalReference1502237; capture `IBM-PCXT-TechnicalReference.raw.txt` (pdftotext -raw over that item's OCR text layer) and the PDF are in the documents folder; class maker-guide, text ocr, archived copy recorded. NEEDS-OCR: none.

OLD ENTRY WRONG: the dispatch line carries no old dictionary, so there was nothing to contradict. The local candidate pointer (`joystick.cpp:211`) names the right file and port but only one handler: the file has two pairs (timed and untimed), selected by the `timed` option and installed at 211-215.

QUESTIONS: none about the check's rules. One tooling note, not a rule: `rows quote` cannot resolve a capture that lives only in a lane's `knowledge_index` table, because it takes no dictionary path and reads only the core table; digests for such a capture can only be written with `rows quote --stamp <dictionary>`.

CALLEES: none added or changed; `PIC_FullIndex` was already `none:accessor` and is the only call the regions make.