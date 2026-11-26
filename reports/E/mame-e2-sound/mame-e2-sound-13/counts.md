# Counts for slice mame-e2-sound-13 (dictionary `aica`)

## Entries

- Written: 34 of 34 listed in `entries.tsv`; `slice_complete.py` answers "all entries written".
- Not written: none.
- Access: 31 `write`, 3 `read`. The three read ones are the registers whose value is produced
  on the read path: 0x2810 (envelope monitor), 0x2814 (current address) and 0x45C0 (external
  inputs). `entries.tsv` lists them as `:write`, a spelling every id of the list carries
  including 0x45c0, whose own name says "(read)"; the handler lines win, and the lane's
  completeness checker matches by key, not by the access suffix.

## merged.tsv

15 lines. They are not folds: the slice's list spells the keys with four hex digits and lower
case (`0x0000`, `0x288c`), and `rows check` refuses anything but the canonical spelling
(`0x00`, `0x288C`). A listed key whose spelling already equals the canonical one needs no line.
Every line maps a listed key to the entry that covers the same register.

## Rows

- Total: 85, with 132 quotes.
- By party: `mame` 85, `doc` 0, `dosbox-x` 0 (the dictionary declares MAME only).
- By `vs`: `extra` 85. No `differs`, `absent` or `place` row, and no verdict closure: the
  dictionary is `source: emulator`, so there is no `doc` row to be about.
- By subject: `is` 34, `write` 32, `read` 13, `when` 6.

## Closures

- `key` 24 (the `switch` line of the handler each entry's region belongs to).
- `build` 1 (`aica.cpp:569`, the `#if 0` arm inside the key-on case).
- No `agrees`/`unfollowed`: an emulator dictionary has no `doc` row to close.

## Callees added

Added to `callees.json`, none changed:

- `mame:Get_RR` -> `none:accessor`
- `mame:CheckPendingIRQ_SH4` -> `writes`
- `mame:src/devices/sound/aica.cpp midi_in` -> `writes`
- `mame:src/devices/sound/aica.cpp start` -> `writes` (the `m_DSP.start()` call at
  `aica.cpp:927`; the generic `mame:start` was `open` and would not resolve for this call)
- `mame:MSLC` -> `none:macro`
- `mame:AFSEL` -> `none:macro`

## Documents

- Found: Sega's *Dreamcast Hardware Specification Outline* (Rev. 0819, 25.10.99), obtained from
  archive.org (`DreamcastHardwareSpecificationOutline`). It is an official Sega document and its
  chapter 4 describes the AICA, but only as a block: package, clocks, memory size, a block
  diagram and the sound-source summary table (64 channels, PCM/ADPCM, 44.1 kHz). It gives no
  register address, bit field or command, so no entry can quote it as its official region.
- Added to the document table: none.
- NEEDS-OCR: none.
- MAME's own header cites no document; bitsavers has no Sega component folder and no AICA
  document under Yamaha; datasheetarchive.com returned unrelated parts. The five places are
  recorded in the dictionary's `searched`.

## Source contradictions met

- `aica.h:83` comments `cur_addr` as a 24.8 address; `SHIFT` is 12 (`aica.cpp:35`) and one
  sample is `1 << SHIFT` (`aica.cpp:401`, `1125-1126`), so the accumulator carries 12 fraction
  bits. The entry says "twelve fraction bits" and not the header's 24.8.

## Audit

One read-only pass (`opt-postwork-auditor`, sonnet). Six findings, each verified by reading the
code:

1. The dump the auditor read was one regeneration behind (three sentences and one row). Already
   corrected before the finding was read; the delivered `review-aica.txt` is generated from the
   final dictionary.
2. 0x2812 row 1 said "no handler" for 0x12-0x17, which is false on the read path (0x14/0x15 are
   the current-address monitor, entry 0x2814). Fixed: "no write handler of their own".
3. 0x45C0 rows contradicted each other on how many addresses the read reaches; `EXTS` is a
   two-word array (`aicadsp.h:33`) and the read branch covers 0x45C0-0x45C7. Fixed: row 1 names
   the base, row 2 says 0x45C4 and 0x45C6 read past the array.
4. 0x2814 row 2 called the accumulator 24.8 while shifting by twelve. Fixed as above.
5. 0x00 row 1 read "sample address bits 6-0" for what are address bits 22-16. Fixed.
6. The access label of 0x2810, 0x2814 and 0x45C0 said write while their rows and regions are the
   read path. Fixed: `access: read` on the three.

## Check

`rows check --partial` on `aica.json`: exit 0, 34 entries, 226 items, 0 open, 0 faults.
The same without `--partial`: exit 0.
`--partial` is the one the mandate asks for; the dictionary still does not cover every register
of the chip (global word 0, 0x0C/0x0E, the unwritten 0x2048-0x27FF and 0x2D08-0x2FFF areas, and
the DSP gaps are not entries), which the rows format has no completeness list to express.
