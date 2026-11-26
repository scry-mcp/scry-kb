All files are in place and the check is clean. Final report:

**SLICE**: `dx-g10-vga_xga-01`, lane `dx-g10-vga_xga`, dictionary `vga_xga` (28 listed keys, S3 XGA accelerator registers at hex 8100 to 8198), emulator `dosbox-x`.

**WRITTEN**: 20 entries covering all 28 keys. Eight are ranged over the two halves of one packed dword, recorded as one entry each because the datasheet gives one table row per pair:

`0x8100..0x8102`, `0x8104..0x8106`, `0x8108..0x810A`, `0x810C..0x810E`, `0x8110`, `0x8120`, `0x8124`, `0x8128`, `0x812C`, `0x8134..0x8136`, `0x8138..0x813A`, `0x813C..0x813E`, `0x8140`, `0x8144`, `0x8148..0x814A`, `0x8180`, `0x8184`, `0x8190`, `0x8194`, `0x8198`.

No `merged.tsv` line is needed: every listed key lies inside its covering entry's range. Rows: 74 of `doc`, 10 of `dosbox-x`. Verdicts: 54 `agrees` closures, 6 `differs` notes, 4 `extra` notes, no `unfollowed` or `absent`.

**NOT WRITTEN**: none.

**CHECK**:
- `rows check --partial .../vga_xga.json` exit code **0** (20 entries, 300 items, 0 open, 0 faults; official lines 199, every one owned by an entry).
- `slice_complete.py` exit code **0** ("all entries written").

**DOCUMENTS**: found and added, both maker datasheets from S3 Incorporated through bitsavers, captured with `pdftotext -raw` 26.10.0 and kept with their PDFs in `~/.local/state/scry/documents/`, with a row for each added to this lane's `pkg/knowledge_index/datasheets.json`:
- `S3-Trio64.raw.txt`, DB014-B "Trio32/Trio64 Integrated Graphics Accelerators", March 1995 (drawing registers).
- `S3-Trio64VPlus.raw.txt`, DB018-A "Trio64V+ Integrated Graphics/Video Accelerator", July 1995 (the five streams processor registers).
- NEEDS-OCR: none.

**OLD ENTRY WRONG**: nothing to report. The slice's `entries.tsv` names no old dictionary for any key, so there was no old entry to contradict; the local model's `candidates.md` pointed at the right DOSBox-X lines and every one of them was verified in the source before it was used.

**QUESTIONS**:
1. A document line belongs to one entry only, so a statement the datasheet makes once for a whole family (the packed-MMIO column header of Table 13-1, the "single 32-bit write" of section 13.3.2) cannot be quoted by the entries it governs, only linked to from the entry that owns it. I resolved it by writing the packed behaviour of 8104, 8108 and 810C as `extra` notes of DOSBox-X (`if(len==4)`), not as `doc` rows, and the pair rows now state only what their own table row shows. This blocks `0x8104..0x8106` rows 4 and the same rows of `0x8108..0x810A` and `0x810C..0x810E` from being `doc` rows. Is `links` the intended answer, and is `extra` right for those three?
2. The 12-line cap on a quote leaves a register's value table unquotable when OCR interleaves diagram fragments into it (Trio64V+ lines 9203-9215 are 13 lines), so "Other values reserved" at 9215 stays out of the declared region of `0x8180` row 3. Is a row allowed to cite the table as two quotes and skip the noise lines?

**CALLEES**: none added or changed; no region of these entries calls a function the table must decide.