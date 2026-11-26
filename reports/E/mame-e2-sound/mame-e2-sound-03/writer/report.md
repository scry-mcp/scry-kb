SLICE
mame-e2-sound-03, dictionary `k007232` (Konami 007232 PCM controller, registers), emulator `mame`.

WRITTEN
14 entries, all of the slice: `k007232:register:0x00:write` through `k007232:register:0x0D:write` (ids 0x00-0x09, 0x0A-0x0D). 30 rows, all `of: mame`, `vs: extra` (14 `is`, 14 `write`, 2 `when`), 79 quotes; 50 closures (48 `as: key` over the dispatch tests, 2 `as: dead` over the debug WAV block of `start()`).

NOT WRITTEN
None.

CHECK
- `k007232.json`: `rows check` rc=0, `rows check --partial` rc=0, both "TOTAL entries 14, items 132, open 0, faults 0".
- After adding callees, the two dictionaries beside it were re-checked: `pokey` rc=0, `x1010-registers` rc=0.

DOCUMENTS
None found; none added to the table; no NEEDS-OCR. The five `searched` places and what each gave are in the header: the MAME header cites no document; a web search found no Konami page with a manual; the bitsavers components listing (fetched, 41,006 bytes) has no Konami entry; a search aimed at archive.org found no manual, datasheet or schematic; datasheetarchive.com answered HTTP 404 on both search paths. There is no accepted Konami document for this part, so the dictionary is `source: emulator` and every row is a note of MAME.

OLD ENTRY WRONG
- The listed keys `0x10`, `0x11`, `0x12`, `0x13` are not registers: the chip's write offsets are 0 to 13, and drivers map `0x00-0x0D` (`map(0xb000, 0xb00d)` in `tmnt.cpp` and others). The handler tests `offset == 12` (external port), `offset == 13` (loop flags) and `offset < 12`; offset 16 to 19 reaches no branch. The lane builder read the decimal values 10-13 as hex. The four were written as `0x0A`, `0x0B`, `0x0C`, `0x0D`, and `merged.tsv` maps each listed key onto its covering entry so the lane can close them.

QUESTIONS
- `region.value` is what should let a whole handler be one region for one key (`offset=12` works: the lister follows `if (offset == 12)` and lists only that path). It does not work for offsets 0-11: the dispatch is `switch (offset - reg_index)`, and `reg_index` is the local `(offset >= 6 ? 6 : 0)` on line 125, which the lister treats as a plain local and does not substitute. The result is that twelve entries need a `case` region plus four `key` closures (lines 113, 118, 122, 127) each, and their common prologue (line 111's store, line 109's `update`) falls outside every region. Following a local assigned from the key's own expression would collapse that; the row it blocks is every `write` row of 0x00-0x0B, which now says "stores the byte at its offset" without the store being a listed item of its own entry.

CALLEES
Added 7 to `callees.json`, none changed: `mame:start` → `open` (its body is a region of the trigger entries); `mame:read_sample` → `engine` (also added to the header's `engine` list); `mame:m_port_write_handler` → `writes` (the callback hands the byte to the board, which acts on it, usually as volume); `mame:wav_open` and `mame:wav_add_data_16` → `none:log`; `mame:snprintf` → `none:libc`; `mame:sample_rate` → `none:accessor`.

The audit (`opt-postwork-auditor`, sonnet) raised two findings; both were verified in the source and fixed: six channel-B `write` rows generalised "an offset of six or more" past offsets 12 and 13 and past the switch (now "the write to this register"), and the two trigger rows claimed registers 2-4 (8-10) hold the start address without quoting line 138 (now quoted). Files in the slice folder: `review-k007232.txt`, `counts.md`, `times.tsv`, `merged.tsv`, `check-k007232.txt`, `check-partial-k007232.txt`.