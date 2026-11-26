**SLICE** mame-snd3-07, lane mame-snd3, dictionary `ym2612` (emulator `mame`), keys `0x80..0x1B7`.

**WRITTEN** 16 entries covering all 19 listed keys, 55 rows (13 `doc`, 42 `mame`; 32 `extra`, 10 `place`), 18 `agrees` closures, 100 quotes.

- official: `0x80..0x8F`, `0x90..0x9F`, `0xA0..0xA7`, `0xA8..0xAF`, `0xB0..0xB3`, `0xB4..0xB7`
- `source: emulator`: `0x130..0x13F`, `0x140..0x14F`, `0x150..0x15F`, `0x160..0x16F`, `0x170..0x17F`, `0x180..0x18F`, `0x190..0x19F`, `0x1A0..0x1A7`, `0x1B0..0x1B3`, `0x1B4..0x1B7`
- merged, one line each in `merged.tsv`: `0xA0..0xA3` and `0xA4..0xA7` into `0xA0..0xA7`; `0xA8..0xAB` and `0xAC..0xAF` into `0xA8..0xAF`; `0x1A0..0x1A3` and `0x1A4..0x1A7` into `0x1A0..0x1A7`. The data sheet's map gives one row per pair (`$A0~$A6`, `$A8~$AE`), and MAME holds each pair as one value (`ch_block_freq = word(0xa4,…,0xa0,…)`).

**NOT WRITTEN** none.

**CHECK** `rows check --partial ym2612.json` → **rc=0** (TOTAL entries 29, items 670, open 0, faults 0; official lines 83, owned by an entry 83, owned by none 0). `rows check ym2612.json` without `--partial` → **rc=0** as well.

**DOCUMENTS** none found and none added: `YM3438.raw.txt` (Yamaha's YM3438 data sheet, OCR, `maker-datasheet`) was already in `pkg/knowledge_index/datasheets.json` from an earlier slice. I extended that document's declared `official` lines from `209-219, 239-248, 394-402, 409-426` (48 lines) to those plus `230-238, 327-338, 403-408, 427-434` (83 lines), so the map rows of `$80`–`$B6` and the bit-name column of the same map are declared and every declared line is owned. No NEEDS-OCR, no `unreadable.txt` chip.

**OLD ENTRY WRONG** two places:
- The old dictionary made `0xA0..0xA3`/`0xA4..0xA7`, `0xA8..0xAB`/`0xAC..0xAF` and `0x1A0..0x1A3`/`0x1A4..0x1A7` six separate keys; the document prints one map row for each pair, so the pairs are one entry each (above).
- The old names `0xA8..0xAB`–`0xAC..0xAF` "channel 2 …" copy MAME's header comment "(channel implicitly #2)", which is zero-based; the data sheet calls it `3CH-3Slot` and MAME's code tests `choffs == 2`, the third channel. Read by a person, "channel 2" is the second. The rows say "the special mode" and "the third channel".

**QUESTIONS** the verdict rule's `source: emulator` clause against line ownership. The rule says an entry is `source: emulator` only when no official document speaks of it at all; the YM3438's port table (capture lines 166-167) says channels 4 to 6 are written at the same `$30~$B6` addresses through the other port, so the document does speak of the second bank. But a declared official line belongs to exactly one entry's region, and every map line is the first-bank entries'; a second-bank entry has no line it may quote as its own, so it cannot carry a `doc` row. I followed the lane's precedent (`ym2608`'s `0x130..0x1B7` entries are `source: emulator`, their `searched` naming what the manual gave): the ten second-bank entries here are emulator-only, and each says in `searched` that the maker's data sheet names channels 4 to 6 in its port table. If the rule is meant strictly, those ten entries need a mechanism that lets a `doc` row quote a line another entry owns.

**CALLEES** none added, none changed.

**AUDIT** one read-only pass (`opt-postwork-auditor`, sonnet), six findings, all verified against the source and all fixed: the latch rows said `$A4`–`$A7` and `$A0`–`$A3` where the low-bits-11 addresses are rejected before the latch (`$A4`–`$A6`, `$A0`–`$A2`; likewise `$AC`–`$AE`/`$A8`–`$AA` and `$1A4`–`$1A6`/`$1A0`–`$1A2`); the `0x90` verdict did not name its register base (the `op_ssg_eg_*` getters are now cited); `0xB0`'s "eight connections" now quotes the table's eight entries and the 3-bit getter; `0xB4`'s PM note now quotes the branch body rather than its condition, and its pan note quotes the map's "Pan left"/"Pan right" lines; `0x90`'s SSG-EG note now quotes the key-on path and the inversion's application. `check --partial` re-run after the fixes: rc=0.

Files in the slice folder: `merged.tsv`, `counts.md`, `review-ym2612.txt`, `times.tsv`, and my working script and review extract under `writer/`.