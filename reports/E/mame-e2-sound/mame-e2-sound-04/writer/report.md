SLICE
mame-e2-sound-04, lane mame-e2-sound. Dictionary `c6280` (kind `register`, scope `c6280`), `source: emulator`, at `pkg/knowledge_rows/c6280.json`.

WRITTEN
10 entries, every key of `entries.tsv`: `c6280:register:0x00:write` … `0x09:write` (34 rows, 65 quotes, all `of: mame`, all `vs: extra`; 10 closures `c6280.cpp:229 as key`). `slice_complete.py` reports "all entries written", rc 0. `candidates.md` was used only as a pointer: its ten line numbers (231, 235, 239, 243, 247, 265, 269, 286, 290, 294) are correct against `c6280.cpp`; every quote was read from the pinned tree and stamped by the tool.

NOT WRITTEN
None.

CHECK
`rows check --partial c6280.json`: rc 0 (TOTAL entries 10, items 38, open 0, faults 0).
Red control, a copy in `/tmp/c6280/red/` with one quote's digest falsified: rc 1, naming `row 1: c6280.cpp:194 no longer gives its digest`. An earlier draft with unclosed items also gave rc 1 with the OPEN items listed.
`rows review c6280.json`: rc 0, in `review-c6280.txt`.

DOCUMENTS
None found and none added. Searched, each with its result in the header's `searched`: MAME's own source header (thanks Paul Clifford for his PSG documentation, a third party, and cites no document of Hudson); the maker's site (`hudson.co.jp` did not answer, `hudsonsoft.net` does not resolve, Hudson Soft absorbed by Konami); bitsavers.org (components listing has no Hudson folder; `nec/` and `epson/` checked, no HuC6280); archive.org (search for HuC6280: fourteen items, none a maker datasheet or manual); datasheetarchive.com (a search page for c6280 that names no document). NEEDS-OCR: none.

OLD ENTRY WRONG
Nothing contradicted. The old names hold against the code: bit 7 enables, bit 6 selects direct D/A, bits 4-0 are the volume, bits 0-1 choose the LFO mode. Two details the old list does not carry, now rows: the selector stores values 6 and 7 as well but the renderer loops over six channels (0x00 row 3, 0x04 row 6), and MAME's own layout comment pairs bits 7-6 into four modes while the code tests each bit alone (0x04 row 5).

QUESTIONS
None. Every rule of the check found something I could write as written; the one place it constrained me is uniform for an `emulator` dictionary: with no `doc` row, `absent` is not available, so a behaviour the code omits (a mode field never decoded) is stated positively as what the code does read, not as an absence.

CALLEES
None added or changed. The entries call only `BIT`, already `mame:BIT -> none:accessor`. Header `engine` is empty: `m_stream->update()` sits before the switch and the coverage lister raises no item for it.

Files in the slice folder: `review-c6280.txt`, `counts.md`, `times.tsv`. One audit (`opt-postwork-auditor`, sonnet) returned five findings; I verified all five against the source and fixed all five, plus a wrong-file quote the review itself exposed (`m_channel[8]` pointed at `c6280.cpp:49` instead of `c6280.h:49`).