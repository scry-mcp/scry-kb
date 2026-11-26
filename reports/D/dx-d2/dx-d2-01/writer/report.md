SLICE
dx-d2-01, lane dx-d2, dictionary `vectors`: the IBM PC interrupt vectors 00h to 15h for DOSBox-X. Files: `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d2/pkg/knowledge_rows/vectors.json`, and in the slice folder `review-vectors.txt`, `counts.md`, `times.tsv`.

WRITTEN
22 of 22 listed entries, one per key, no ranged key and no `merged.tsv`: `ibm-pc:vector:0x00` through `ibm-pc:vector:0x15`. 67 rows (46 `doc`, 21 `dosbox-x`), 36 `agrees` closures over 19 doc rows, 2 `structure` closures; DOSBox-X notes: 15 `place`, 4 `extra`, 1 `absent` (INT 05 prints nothing), 1 `differs` (INT 09 raises NMI instead of IRQ1 on the PCjr).

NOT WRITTEN
None. Vectors 16h to FFh belong to slices dx-d2-02 and dx-d2-03.

CHECK
`rows check --partial .../vectors.json`: exit 0 (22 entries, 325 items, open 0, faults 0). Without `--partial`: exit 0.

DOCUMENTS
None found, none added, no NEEDS-OCR. Every entry rests on Ralf Brown's Interrupt List already in the harness (`rbil61`: `OVERVIEW.LST` for the vector table, `INTERRUP.A`/`INTERRUP.B` for each standard section).

OLD ENTRY WRONG
The old names take the first entry RBIL lists for that interrupt number instead of the standard use the table gives. Named wrongly: 0x10 as "COPROCESSOR ERROR" (the table says VIDEO, with the coprocessor error as its second use), 0x11 as "ALIGNMENT CHECK" (the table says BIOS equipment list, with the alignment check second), 0x13 as "DISK - RESET DISK SYSTEM" (a service of INT 13h, not the vector), 0x14 as "SERIAL - Digiboard..." (a third-party use), 0x15 as "Microsoft TSR Specification" (a vendor entry; the table says CASSETTE). The list also contradicts itself on INT 06's CPU level: `OVERVIEW.LST` line 13 says (80286+) and `INTERRUP.A` line 557 says (80186+); the entry quotes both titles and states no level.

QUESTIONS
None.

CALLEES
None added, none changed.

NOTE
A concurrent session corrected four rows after my audit (0x02 row 3 `place` to `extra`, 0x05 rows 3 and 5 wording, 0x09 row 2's `agrees` replaced by a `differs` note because on the PCjr the keyboard raises NMI, 0x11 gained an `extra` note), and regenerated `review-vectors.txt`, `counts.md` and the `end` line of `times.tsv`. I verified the check exit codes and the review after those edits. The `start` mark in `times.tsv` is the birth time of the session's writer folder, because the session opened before the first `date +%s` could run.