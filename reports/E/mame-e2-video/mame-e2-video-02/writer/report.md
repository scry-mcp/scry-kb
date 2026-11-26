SLICE
mame-e2-video-02, dictionary `ppu2c0x` (9 listed keys: the eight CPU ports 0x2000-0x2007 and the sprite DMA port 0x4014). Written into `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-e2-video/pkg/knowledge_rows/ppu2c0x.json`; `source: emulator`, `searched` names the five fixed places.

WRITTEN
9 of 9 entries: `ppu2c0x:register:0x2000`, `0x2001`, `0x2002`, `0x2003`, `0x2004`, `0x2005`, `0x2006`, `0x2007`, `0x4014`. 53 rows, all of party `mame` (52 `extra`, one `place`), 107 quotes from `ppu2c0x.cpp`, `ppu2c0x.h` and `nes.cpp`.

NOT WRITTEN
None.

CHECK
`ppu2c0x.json --partial`: exit 0 (TOTAL entries 9, items 111, open 0, faults 0). The same dictionary without `--partial` also exits 0.

DOCUMENTS
Found none, added none, no NEEDS-OCR. MAME's header cites no document; Ricoh and Nintendo publish no 2C02 datasheet; bitsavers' components listing answers HTTP 403 and a search found no Ricoh folder; archive.org gave no PPU manual; datasheetarchive.com gave unrelated parts. The "NES-001 Documentation" that circulates is Jeremy Chadwick's, not Nintendo's, and was not taken as a maker document.

OLD ENTRY WRONG
The dispatch named none: the last column of `entries.tsv` is empty and no `ppu2c0x` dictionary exists in the older tree. Nothing to contradict.

QUESTIONS
The negation rule blocks one true fact. Register 2's write takes the write switch's default arm, which does nothing to the status register; the whole body that would show it is the switch, 93 lines, over the 12-line quote bound. I dropped that row rather than assert routing my quotes cannot prove; the entry keeps only the row that the byte lands in the data latch. If you want the fact, the rule needs a way to cite a whole switch.

CALLEES
Seven decisions added to the lane's table, none changed:
- engine: `mame:adjust_icount`, `mame:execute`, `mame:m_latch` (each named in the header's `engine`).
- `mame:device` none:accessor; `mame:readbyte` none:accessor; `mame:writebyte` writes.
- `mame:write_to_spriteram_with_increment` open (its body is a region of 0x2004).

Audit
One `opt-postwork-auditor` (sonnet) over `rows review`; every finding was checked against the source and fixed. Four blocking: bits 1 and 2 of 0x2001 were stated backwards; 0x2001's write claimed to do nothing else while the write tail also loads the data latch; 0x2003's increment and 0x2004's store were unconditional where the rendering guard applies; 0x4014's write-only mapping quoted one line instead of the whole map. The tidy ones were taken too (read rows no longer claim the default arm without the switch; notes name ports in hex). `review-ppu2c0x.txt`, `counts.md`, `times.tsv` and `check-ppu2c0x.txt` are in the slice's folder.

One thing outside the slice: the stop hook flagged pid 89941, an orphan of another run (SCRY-APPS phase 8, F4). I did not kill it; I recorded it with `process-check.py --accept 89941`. Kill it if that run is dead.