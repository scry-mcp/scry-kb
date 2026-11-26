k007232 — counts

WRITTEN
- 14 entries of 14 listed: k007232:register:0x00:write through 0x0D:write.
- 30 rows, all of mame: 14 `on: is`, 14 `on: write`, 2 `on: when`. 77 quotes.
- All 30 notes are `vs: extra`: the dictionary is `source: emulator`, so no doc row, no
  verdict class (agrees 0, differs 0, absent 0, unfollowed 0).
- 50 closures: 48 `as: key` over the dispatch tests (lines 113, 118, 122, 127 of each write
  entry) and 2 `as: dead` over the debug WAV block of start() (157-172), one per trigger entry.
- Longest row: 28 words.

CHECK
- `rows check` rc=0 and `rows check --partial` rc=0, both "TOTAL entries 14, items 132,
  open 0, faults 0" (outputs in check-k007232.txt and check-partial-k007232.txt).
- The two dictionaries beside it in the same folder were re-checked after the callee table
  grew: pokey rc=0, x1010-registers rc=0.

AUDIT (one read-only pass, two findings, both verified in the source and both fixed)
- "An offset of six or more selects channel B" generalised past lines 12 and 13, which do
  not reach the channel selection, and past the switch for the trigger rows. Rewritten as
  "the write to this register".
- The trigger rows said the start address is held by registers 2-4 (8-10); line 138 was
  not quoted. It is now.

LISTED BUT RENAMED
- The four listed keys 0x10, 0x11, 0x12 and 0x13 are offsets 16 to 19 of a chip whose
  registers are offsets 0 to 13 (drivers map 0x00-0x0D; the handler tests `offset == 12` and
  `offset == 13` and `offset < 12`). They were written 0x0A, 0x0B, 0x0C and 0x0D, and
  merged.tsv carries the four lines so the lane can close the listed keys on them.

NOT WRITTEN
- None.

CALLEES ADDED (callees.json, none changed)
- mame:start -> open (its body is a region of the two trigger entries)
- mame:read_sample -> engine (added to the header's engine list)
- mame:m_port_write_handler -> writes (the callback hands the byte to the board, which acts on it)
- mame:wav_open -> none:log
- mame:wav_add_data_16 -> none:log
- mame:snprintf -> none:libc
- mame:sample_rate -> none:accessor
(update, BIT, machine, side_effects_disabled were already decided.)

DOCUMENTS
- Found: none. Added to the document table: none.
- Searched, each with what it gave, in the dictionary's `searched`: the MAME header (no
  citation), a web search (no Konami page), the bitsavers components listing (no Konami
  entry; fetched, 41,006 bytes, zero matches), a search restricted to archive.org (no
  manual, datasheet or schematic), datasheetarchive.com (HTTP 404 on two search paths).
- NEEDS-OCR: none. No capture was met, so none was tried.

OUTSIDE THIS DICTIONARY
- The chip's sound_stream_update reads the register file (m_wreg[13] for the loop flag) but
  is not a region of any entry: only what a register's handler reaches is in this dictionary.
