# wss, slice dx-g10-wss-01

## Entries

- Written: 25 entries, covering the 28 listed keys. One entry is ranged, `0x00..0x03`, because
  the window's first four addresses are one configuration register the emulator handles in one
  branch; its range holds all four listed keys, so `merged.tsv` has no line.
- Not written: none. Keys `0x1C..0x1F` belong to slice dx-g10-wss-02 and are not touched.

| key | name | rows |
|---|---|---|
| 0x00..0x03 | WSS config register | 6 |
| 0x04 | Index address register | 10 |
| 0x05 | Indexed data register | 5 |
| 0x06 | Status register | 5 |
| 0x07 | PIO data register | 5 |
| 0x08 | Playback data format | 7 |
| 0x09 | Interface configuration | 7 |
| 0x0A | Pin control | 5 |
| 0x0B | Error status and init | 6 |
| 0x0C | Mode and ID | 5 |
| 0x0D | Loopback control | 6 |
| 0x0E | Playback upper base | 5 |
| 0x0F | Playback lower base | 4 |
| 0x10 | Alternate feature I | 7 |
| 0x11 | Alternate feature II | 7 |
| 0x12 | Left line input | 6 |
| 0x13 | Right line input | 6 |
| 0x14 | Timer lower base | 4 |
| 0x15 | Timer upper base | 2 |
| 0x16 | Reserved register | 4 |
| 0x17 | Alternate feature III | 4 |
| 0x18 | Alternate feature status | 5 |
| 0x19 | Version and chip ID | 5 |
| 0x1A | Mono input and output | 8 |
| 0x1B | Reserved register 3 | 4 |

## Rows

- 138 rows: 105 `doc`, 33 `dosbox-x`.
- Doc rows by subject: `is` 35, `write` 25, `read` 16, bit or bit-range rows 29.
- Verdicts by class: `agrees` closures 57, notes `differs` 30, notes `extra` 3.
  An `is` doc row owes no verdict, which is why 105 doc rows carry 87 verdicts.
- Closures: 57 `agrees`, 124 `structure`, 1 `layout` (a page header line of the capture).
- The read-only audit of the rows found 18 defects; 15 stood on reading and are fixed here. The
  five wrong bit positions it caught (`CFS2-CFS0`, `SPE`, `APAR`, `XTALE`, `MIA3-MIA0`) were
  checked against the datasheet's own D7..D0 lines, not its prose: the emulator's header puts
  APAR at bit 3 where the CS4231A has it at bit 2, which is now a `differs` note, not a row.

## Callees

41 decisions added to `pkg/knowledge_rows/callees.json` (671 -> 712), none changed:
`open` for UpdateFreq, StartCalibrate, ArmTimer, TimerTick, RaiseIRQ, WritePort, ReadPort;
`none:log` for LogPlay; `none:accessor` for SampleRate, PlaybackEnabled, BytesPerPeriod,
GetDMAChannel, MIXER_FindChannel, SetIRQ, SetPlaybackDMA, SetMixerShim, SetAux, SetDacChannel;
`none:libc` for pow; `engine` for the rest of the CS4231's helpers and the PIC and mixer calls
(see the table for the list).

## Documents

- Found and added: `CS4231A.raw.txt`, Crystal Semiconductor CS4231A, DS139PP2, September 1994,
  a text layer, captured with `pdftotext -raw` 26.10.0. PDF and capture in
  `~/.local/state/scry/documents/`; its row added to the package's
  `knowledge_index/datasheets.json`. It supplies the bits of R0-R3 and I8-I31 (keys 0x04-0x1B)
  and, in its CDB4231/4248 appendix, the board ID and auto-select register (keys 0x00-0x03).
- Not found: no maker document gives the bit layout of the WSS auto-select register. Searched
  MAME's `wss.cpp` header (cites none), Cirrus Logic's site (the part is obsolete, no public
  datasheet page), bitsavers (both the `pdf/` tree and `components/crystalSemiconductor`),
  archive.org (Windows Sound System items are installation disks), and the datasheet indexes
  (they host the same CS4231A scan). The emulator's layout of that byte is written as the one
  `extra` note.
- NEEDS-OCR: none. No document used here needed OCR.

## The capture's shape

The CS4231A PDF lays its text in two columns, and `pdftotext -raw` glues each page's header to
the first line of the text that follows it, so a quoted line can begin with `32 DS139PP2` and
end inside a register's description. Rows quote those lines as they are; the one line that
holds nothing but a page header is closed `layout`.
