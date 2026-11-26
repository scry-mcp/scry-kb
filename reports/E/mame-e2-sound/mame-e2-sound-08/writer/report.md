SLICE
mame-e2-sound-08, lane mame-e2-sound — dictionary `c352`, 10 entries listed.

WRITTEN
10 of 10: `c352:register:0x00:write`, `0x01`, `0x02`, `0x03`, `0x04`, `0x05`, `0x06`, `0x07`, `0x200`, `0x202`. 44 rows (15 `is`, 16 `when`, 9 `write`, 3 `read`, 1 `reset`), all of mame and all `vs: extra`; 91 quotes; 6 closures in entry 0x202 (1 `build` over the PCM-log arm, 5 `structure` over braces). File: `pkg/knowledge_rows/c352.json`.

NOT WRITTEN
None. No `merged.tsv` is needed: every listed key is its own entry, written with the listed spelling.

CHECK
- `c352`: `rows check` rc=0, `rows check --partial` rc=0, both `TOTAL entries 10, items 79, open 0, faults 0` (`check-c352.txt`, `check-partial-c352.txt`).
- Its neighbours in the folder were not touched and `callees.json` was not edited.

DOCUMENTS
- Found: none. Added to the table: none.
- Searched, each with what it gave, in the dictionary's `searched`: the MAME header (no citation, only credits); a web search (emulator sources and a vgmrips wiki page, no Namco page); the bitsavers components listing (HTTP 403) and a site search (unrelated documents only); a search aimed at archive.org (no manual, datasheet or scan); a search naming datasheetarchive.com (no document list).
- NEEDS-OCR: none. No capture was met, so none was tried.

OLD ENTRY WRONG
- The old names say slot 0 of a voice lives at "offsets 0x000-0x1F0". The code indexes `m_c352_v[offset / 8]` with `offset < 0x100`, so 32 voices × 8 registers end at 0x0FF; slot 0 is 0x000, 0x008, ... 0x0F8. The same overstatement applies to all eight slot names.
- The rest of the pointers held: `reg_map` at 178-188 (read) and 204-214 (write), control at 192/222-226, trigger at 227-257.

QUESTIONS
- The callee table keys a callee by bare name across the whole folder. `mame:read` and `mame:write` are already decided as `shared:x1010:register:0x08..0x7F` for another dictionary, so in `c352` those names would resolve to the X1-010's entry. It did not block this slice (every call item is claimed by a row), but the next dictionary whose handler calls its own `read`/`write` will be closed against the wrong owner unless the table can name the file, as KE2g's question 2 already asks.

CALLEES
- None added and none changed.