# Counts, slice mame-e2-video-02 (ppu2c0x)

The list: 9 keys, the eight CPU ports of the Ricoh 2C0x PPU (0x2000 to 0x2007) and the sprite
DMA port 0x4014, each an entry `ppu2c0x:register:0xNNNN`. The dictionary is `source: emulator`:
no maker document exists for the 2C02, and its `searched` names the five places tried.

Written: all 9 listed keys.

- 0x2000 `PPUCTRL` (9 rows): the store, the mirroring of the block by the driver's map (the one
  `place` row), bits 2, 0-1, 3-4, 5 and 7, and the read that returns the data latch.
- 0x2001 `PPUMASK` (7 rows): the store, bits 0, 1-2, 3-4 and 5-7, and the read of the latch.
- 0x2002 `PPUSTATUS` (7 rows): where its bits are set (rendering), the latch the read builds,
  the security part, the toggle reset, the vblank clear, the returned latch, and the write that
  takes the default arm and only touches the latch.
- 0x2003 `OAMADDR` (4 rows): the store, the increment a data write makes, the read of the latch,
  and what the address feeds.
- 0x2004 `OAMDATA` (5 rows): the read of sprite memory, the write through the sprite memory
  writer with its rendering guard, the render-time drop, and the call itself.
- 0x2005 `PPUSCROLL` (5 rows): the shared toggle, the first write (coarse and fine X), the
  second (fine and coarse Y), the toggle flip, and the read of the latch.
- 0x2006 `PPUADDR` (5 rows): the shared toggle, the two halves of the 14-bit address and what
  the second one makes of it, the toggle flip, and the read of the latch.
- 0x2007 `PPUDATA` (7 rows): the buffered read, the palette branch of the read, the address
  increment on read and on write, the latch callback on both paths, and the masked store.
- 0x4014 `OAM DMA` (4 rows): the page handed to the routine, the 256-byte copy through 0x2004,
  the 513 cycles taken, and the write-only mapping.

Not written: none of the listed keys.

Rows: 53, all of party `mame`: 52 `vs: extra` and one `vs: place`. Quotes: 107, from
`src/devices/video/ppu2c0x.cpp`, `src/devices/video/ppu2c0x.h` and
`src/mame/nintendo/nes.cpp`. The word limits of the review's four checks held on the first pass
except one sentence of 32 words, cut to 30.

The audit of the rows found four defects, all fixed and re-checked: bits 1 and 2 of 0x2001 were
stated backwards (set, the bits SHOW the layer in the leftmost eight pixels; cleared they are
blanked); 0x2001's write said it did nothing else, while the write path's last line also stores
the byte in the data latch; 0x2003's increment and 0x2004's store were stated as unconditional
when both sit under the rendering guard; and 0x4014's write-only mapping quoted one line where
the negation needs the whole map. The tidy findings were taken too: the read rows no longer
claim the default arm without the switch that shows it, and the notes name the ports in hex
(0x2000) rather than the chip's own 0..7 numbering.

Verdicts by class: none. There is no official document, so no `doc` row takes a verdict.

Merged keys: none. The slice lists nine distinct ports and no covering ranged entry, so
`merged.tsv` carries no line.

Callees: added seven decisions to the lane's table:

- `mame:adjust_icount` engine, `mame:execute` engine, `mame:m_latch` engine (the four engine
  names are declared in the header's `engine`), `mame:read_byte` already engine and used.
- `mame:device` none:accessor.
- `mame:readbyte` none:accessor, `mame:writebyte` writes.
- `mame:write_to_spriteram_with_increment` open, its body held as a region of 0x2004.

None of the existing decisions was changed.

Documents: found none, added none, no NEEDS-OCR. MAME's header cites no document; Ricoh and
Nintendo publish none; bitsavers has no Ricoh folder; archive.org gave no PPU manual; the
datasheet indexes gave unrelated parts. The NES-001 "Documentation" that circulates is Jeremy
Chadwick's, not Nintendo's, and was not taken as a maker document.
