SLICE
mame-e2-sound-13, lane mame-e2-sound, dictionary `aica` (AICA registers, MAME's device; `source: emulator`). Files written in the slice folder: `review-aica.txt`, `counts.md`, `times.tsv`, `merged.tsv`, `check-aica.txt`. The dictionary is `pkg/knowledge_rows/aica.json`.

WRITTEN
34 of 34 listed keys; `slice_complete.py` answers "all entries written". 85 rows, 132 quotes.
Ids: `aica:register:0x00`, `0x18`, `0x14`, `0x1C`, `0x24`, `0x2804`, `0x2808`, `0x2812`, `0x2880`, `0x2884`, `0x2888`, `0x288C`, `0x2890`, `0x2894`, `0x2898`, `0x289C`, `0x28A4`, `0x28A8`, `0x28B4`, `0x28B8`, `0x28BC` (all `:write`), `0x2810:read`, `0x2814:read`, `0x2000:write`, `0x2D00:write`, `0x2D04:write`, `0x3000:write`, `0x3200:write`, `0x3400:write`, `0x4000:write`, `0x4400:write`, `0x4500:write`, `0x4580:write`, `0x45C0:read`.
`merged.tsv` carries 15 lines that are not folds: the list spells keys `0x0000`/`0x288c` and `rows check` refuses anything but `0x00`/`0x288C`, so the lines map each listed spelling to the entry that covers the same register. The 19 keys already in canonical spelling need no line.

NOT WRITTEN
None.

CHECK
- `aica.json`, `rows check --partial`: exit 0. `TOTAL entries 34, items 226, open 0, faults 0`. The same command without `--partial`: exit 0.

DOCUMENTS
- Found: Sega's *Dreamcast Hardware Specification Outline* (Rev. 0819, 25.10.99), from archive.org `DreamcastHardwareSpecificationOutline`. Official Sega, chapter 4 on the AICA, but block-level only (package, clocks, memory, block diagram, 64-channel sound-source table): no register address, bit field or command, so it cannot be an entry's official region.
- Added to the table: none. NEEDS-OCR: none.
- MAME's header cites no document; bitsavers has no Sega component folder and nothing AICA under Yamaha; datasheetarchive.com answered 315-6232 with unrelated connectors. All five places are in `searched`.

OLD ENTRY WRONG
- The old key list (`mame-e2-sound-src/local/aica-keys.tsv`) has 36 lines: 0x2808 appears twice (write "MIDI input", read "MIDI output") and 0x28b8 twice (pending write, pending read). The dispatched list folds each pair into one entry; I kept one entry per dispatched key and covered both directions in its rows (0x2808 now has a read row for `UpdateRegR` case 8).
- The dispatched ids end in `:write` for every key, including `0x45c0`, whose own name says "(read)". The handler lines say the value is produced on the read path for 0x2810, 0x2814 and 0x45C0 (their regions are `UpdateRegR`), so those three entries carry `access: read`. A write to them only stores the word; no update case exists for 0x10/0x14, and 0x45C0's write path is commented out.
- 0x2804 is called "DSP block RAM params" in the list; the lines set only the DSP ring-buffer size and pointer (RBL/RBP), so the entry is the ring buffer.
- 0x2812's listed range 0x12-0x17 is "reserved (no-op)"; true for the write path, but 0x14/0x15 do have a read handler (the 0x2814 monitor), so the row says "no write handler of their own".
- Not the old dictionary but the source: `aica.h:83` comments `cur_addr` as 24.8, while `SHIFT` is 12 (`aica.cpp:35`, one sample at `401`/`1125-1126`). The entry states twelve fraction bits, not 24.8.

QUESTIONS
- `merged.tsv` is the only bridge between a listed key's spelling and the canonical key the rows format requires, so a spelling difference is written as if it were a fold. The lane's completeness checker compares key text (`kb_resolve.written`), which is why 15 lines were needed for keys that are the same register. Canonicalizing the listed key in that checker would remove the ambiguity; until then, a reader of `merged.tsv` cannot tell a spelling line from a real fold.

CALLEES
Added to `callees.json`, none changed: `mame:Get_RR` -> `none:accessor`, `mame:CheckPendingIRQ_SH4` -> `writes`, `mame:src/devices/sound/aica.cpp midi_in` -> `writes`, `mame:src/devices/sound/aica.cpp start` -> `writes` (the `m_DSP.start()` call; the generic `mame:start` is `open` and would not resolve), `mame:MSLC` -> `none:macro`, `mame:AFSEL` -> `none:macro`.

The one audit pass (opt-postwork-auditor, sonnet) returned six findings; I verified each by reading the code and fixed five (stale review dump, 0x2812's overbroad "no handler", the 0x45C0 address count, the 24.8/twelve-bit contradiction, and the 0x00 sample-address bits), plus the access labels it raised. Its disposition is in `counts.md`.