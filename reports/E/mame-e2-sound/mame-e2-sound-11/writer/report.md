The slice is closed. Final report as the mandate requires (English, in its order):

**SLICE**: mame-e2-sound-11, lane mame-e2-sound. Dictionaries `c140` (15 entries) and `c219` (20), 35 listed keys, emulator `mame`. Both are `source: emulator`: no public maker document exists for these Namco custom ASICs, and the five fixed search places are recorded in each header.

**WRITTEN**: 35.
- `c140:register:` `0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0A, 0x0B, 0x1F8, 0x1FA, 0x1FE` (all `:write`).
- `c219:register:` `0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x08, 0x09, 0x0A, 0x0B, 0x1F1, 0x1F3, 0x1F5, 0x1F7, 0x1F9, 0x1FB, 0x1FD, 0x1FF` (all `:write`).
- Rows: 102, all `of: mame`, all `vs: extra`; 243 quotes, every one stamped by the tool. `merged.tsv` holds the four listed keys spelled `0xA`/`0xB` that the dictionary keys canonically.

**NOT WRITTEN**: none.

**CHECK**:
- `.claude/kb/rows.sh check --partial …/c140.json` → exit **0** (TOTAL entries 15, items 71, open 0, faults 0).
- `.claude/kb/rows.sh check --partial …/c219.json` → exit **0** (TOTAL entries 20, items 188, open 0, faults 0).
- Both also close with exit **0** when run without `--partial`.
- `slice_complete.py mame-e2-sound-11 …` → `all entries written`, exit **0**.

**DOCUMENTS**: none found, none added, no `NEEDS-OCR`. Searches: the MAME header cites no document; a web search, the archive.org catalogue and the datasheet indexes gave only emulator and tracker pages; bitsavers refused this client (HTTP 403) and a site-restricted search returned nothing. Both dictionaries therefore stay `source: emulator`, with the `searched` records updated to what this session measured.

**OLD ENTRY WRONG**: the dictionaries that were already in the folder had one row contradicted by the lines: `c140` 0x1FE row 1 said bit 0 "turns the timer on and off", but `case 0x1fe` (544-556) only asserts or cancels the interrupt line, and the timer is scheduled only inside `case 0x1fa` (539). Rewritten as the gate the bit is. The volume rows (c140 0x00/0x01, c219 0x00/0x01) also left out the right shift applied to the product; tightened and re-quoted.

**QUESTIONS**: one. `entries.tsv` listed `0xA`/`0xB` while the rows format's canonical spelling is `0x0A`/`0x0B`, and `slice_complete.py` compares the strings raw, so it reported four entries missing that exist. I closed it with `merged.tsv`, but that file is meant for a listed key covered by a ranged entry, not for a spelling difference. Either `entries.tsv` should carry canonical keys or `slice_complete` should canonicalize before comparing; otherwise every slice touching a register 0x0A or 0x0B records a misleading merge.

**CALLEES**: none added, none changed; the rows cite no call whose behaviour they rest on.

Files in the slice folder: `review-c140.txt`, `review-c219.txt`, `counts.md`, `times.tsv`, `merged.tsv`. The single read-only audit (`opt-postwork-auditor`) returned two findings; both were verified against the source and fixed (the 0x1FE row above, and line 232 quoted for the "24 voices" the write-path rows name).