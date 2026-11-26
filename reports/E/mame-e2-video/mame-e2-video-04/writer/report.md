SLICE
`mame-e2-video-04`, dictionary `v9938`, lane `mame-e2-video`, emulator declared: MAME.

WRITTEN
49 of 49 entries: `v9938:register:0x00:write` … `0x17:write` (24), `0x20:write` … `0x2E:write` (15), `v9938:register:0x00:read` … `0x09:read` (10). 200 rows (164 `doc`, 36 `mame`), 234 quotes, 383 official lines declared and all owned. The file is `pkg/knowledge_rows/v9938.json`.

NOT WRITTEN
None.

CHECK
- `rows check v9938.json` → exit 0: `TOTAL entries 49, items 799, open 0, faults 0`; `official lines 383, owned by an entry 261, closed in the dictionary 122, owned by none 0`.
- `rows check --partial v9938.json` → exit 0, same totals.
- `rows review` → exit 0; output in `review-v9938.txt`.

DOCUMENTS
- Found already in `~/.local/state/scry/documents/` as `V9938.xhtml` plus a `V9938.raw.txt` that was a copy of the XHTML with its markup still in it. Regenerated `V9938.raw.txt` as a real text capture with the local `html-text.py` recipe (6087 lines); the XHTML is kept beside it.
- Added to `pkg/knowledge_index/datasheets.json`: the V9938 MSX-VIDEO Technical Data Book (ASCII Corporation and Nippon Gakki), class `maker-guide`, text `layer`, URL `http://map.grauw.nl/resources/video/v9938/v9938.xhtml`, a Wayback copy, and the `pdf` and `capture` digests. The `pdf` digest is of that XHTML page, because the document is a transcription rather than a PDF (see QUESTIONS 1).
- No `NEEDS-OCR`; nothing from `unreadable.txt`.

OLD ENTRY WRONG
- No old `v9938` dictionary exists on disk (the `entries.tsv` line names no path), so nothing was copied and there was no old text to contradict. Two things in the dispatch material are wrong against the lines: the listed names mark `R#32`–`R#46` as "(V9958)", while section 1.6 of the V9938's own book documents them as its command registers and MAME decodes them for both models; and two capture lines contradict their own block, `R#4`'s line repeating `R#10`'s pattern (`00000A16A15A14`, where MAME keeps six bits, mask `0x3f`) and `R#6`'s line carrying `R#11`'s title. Both are recorded in the entries, R#4's mask as a `differs` note.

QUESTIONS
1. The document table's `pdf` field assumes a PDF. This document is an HTML transcription of the maker's manual with no PDF on hand, so the field holds the digest of the page the capture was made from. Is that the intended reading, or should such a document be refused?
2. Two `absent` notes (R#0 bit 6 and bit 5) cite the same whole case body 851-857. The check accepts it; is one body for two absences the intended shape?

CALLEES
- Added `mame:check_int` = `open` (its body is a region of R#0 and of R#1), `mame:position_offset` = `none:accessor`, `mame:cpu_to_vdp`, `mame:command_unit_w`, `mame:vdp_to_cpu` and `mame:rand` = `engine`; the dictionary's `engine` list gained `m_int_callback`, `cpu_to_vdp`, `command_unit_w`, `vdp_to_cpu` and `rand`. No existing decision was changed.

Audit: one `opt-postwork-auditor` pass returned 18 findings. Each was checked against the lines; all stood and all are fixed in the dictionary (two of them, the R#45 write row and the two `|0x80` lines of the S#2 note, had already been corrected before the report arrived). `check-final.txt`, `counts.md` and `times.tsv` are in the slice folder; the run took 1795532826 → 1795534197.