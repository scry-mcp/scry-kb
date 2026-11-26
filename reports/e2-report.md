# Block E2: the second tier, sound and video

2026-11-25. Commit `10e855c` on scry-mame `knowledge-base`, pushed. Battery: 6,080 passed,
5 skipped, 1 failed, coverage 99.02 (floor 98.98). The one red is the reference example, and
it is not the base's fault (below).

## What it wrote

19 slices over two lanes, 312 entries in 18 dictionaries, sealed in 624 parts.

| Dictionary | Entries | Written from |
|---|---|---|
| pokey | 15 | the Atari 400/800 Technical Reference Notes |
| x1010-registers | 11 (8 new, the ranged entry split) | MAME's source, no maker document |
| k007232 | 14 | MAME's source |
| c6280 | 10 | MAME's source |
| nes_apu | 23 | MAME's source and the nesdev register list |
| rf5c68 | 9 | the RF5C68A datasheet |
| k054539 | 13 | MAME's source |
| c352 | 10 | MAME's source |
| es5505 | 6 (45 listed keys folded) | the Ensoniq ES5505 (OTIS) specification, OCR'd here |
| es5506 | 10 (48 listed keys folded) | the Ensoniq ES5506 (OTTO) specification |
| c140, c219 | 15 and 20 | MAME's source |
| scsp | 20 | MAME's source |
| aica | 32 | MAME's source |
| qsound | 7 | MAME's source |
| ymf278b | 16 | the YMF278B manual where legible, the emulator's notes otherwise |
| hd44780 | 8 | the Hitachi HD44780U datasheet |
| ppu2c0x | 9 | the nesdev PPU register list |
| tms9928a | 9 | the TMS9918 data manual, OCR'd |
| v9938 | 49 | the V9938 data book |

The base serves 859 entries (547 before). The reference page carries the 20 new scopes.

## The one red

`test_the_reference_example_is_the_server_s_reply_over_its_dictionaries` fails because the
tour that regenerates the example dies at its `export` step:

```
TypeError: Object of type Overlay is not JSON serializable
when serializing dict item 'overlay'
when serializing dict item 'start'
```

`src/scry_mame/server.py` records the `start` call with the `Overlay` already converted, and
`recording.export` cannot serialise it. The file is SCRY-MCP's by the handover, so it is not
fixed here: SCRY-MCP has the traceback and the reproducer, and the tour is rerun and the
example regenerated once it is fixed. Everything else of E2 is green.

## Two defects met on the way

- **A port key could not be a range.** `keys.canonical` refused `0x0000..0x001F` while
  `keys.query` answered it, so the write path could not hold a shape the read path understood.
  178 of the 240 port sections of Ralf Brown's list are ranges, and five start at 0x0022. Fixed
  on `presence-overlay-knowledge` at `8eafb5b` (one line in `RANGED`, three test cases, one
  ranged port entry in the sample); SCRY-MCP warned; core battery 4,577 passed, coverage
  99.49.
- **A writer wandered.** The POKEY writer spent twenty-one minutes and 18 MB of trace
  downloading and rasterising a manual after its dictionary was written and its check green;
  it was stopped. The writer mandate now says a chip whose capture is already under
  `documents/` uses that capture and downloads nothing, and never renders PDF pages inside a
  slice.

## Cost

Balance 33.05 to 9.08 across E2 and block D together: 23.97 USD. The wrapper's per-run `spent`
lines are cumulative for the account and are not additive; the balance is the bill.

## What E2 leaves for the block's QA

- The example and the tour, after SCRY-MCP's fix.
- The owner's verdict; the parked list is empty: every slice closed with `rows check` rc 0.
