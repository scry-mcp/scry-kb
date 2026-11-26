# vga_tseng, slice dx-g10-vga_tseng-01

- Entries written: 22, covering all 28 listed keys. Seven listed keys (0x1B, 0x1C, 0x1D, 0x1E,
  0x1F, 0x20, 0x21) are one ranged entry, `0x1B..0x21`, recorded in `merged.tsv`.
- Entries not written: 0.
- Rows: 117. By party: 66 doc, 51 dosbox-x.
- Verdicts on the 46 doc rows that owe one: 20 agrees closures, 6 unfollowed closures,
  24 differs notes. Extra notes beside them: 27. No absent note: every register whose
  function the emulator does not implement still stores a byte that a read returns, which a
  program observes, so those rows are `differs`, not `absent`.
- Callees added to `callees.json` (all `engine`, none changed): VGA_SetupHandlers,
  VGA_StartResize, DetermineMode_ET4K, write_p3c6, read_p3c6, write_p3c7, read_p3c7,
  write_p3c8, read_p3c8, write_p3c9, read_p3c9. `IO_Write` was already decided `engine`; it is
  now also named in the header's `engine`.
- Documents found: Tseng Labs ET4000 Graphics Controller data book (1990), class
  `maker-datasheet`, text layer, captured with `pdftotext -raw` 26.10.0. The PDF and the
  capture are in `~/.local/state/scry/documents/`, and the row is in
  `pkg/knowledge_index/datasheets.json`.
- Documents found and not used: Tseng Labs ET4000/W32 Graphics Controller data book (1994),
  an image-only scan with no text layer; the SAB82C176 datasheet on dosdays.co.uk is the
  ET3000 board's RAMDAC, not the Tseng chip.
- Documents missing: an ET3000 data book. Its five entries that the ET4000 book does not
  cover (0x23, 0x24, 0x25 and the zoom bank) and the ET4000 registers the 1990 book omits
  (0x17, 0x31, 0x3F) are entries `source: emulator`, each with its `searched`.
- NEEDS-OCR: none.
- Audit: one read-only `opt-postwork-auditor` (sonnet) over `rows review`; 10 findings, each
  read against the cited lines, all upheld and fixed (0x32 row split by subject and the bit-6
  wording, 0x34 bit-1 clock use, 0x35 SYNR quote, 0x37 bit-2 mask claim, 0x3C6 four-read
  gate and INT 10h call name, 0x3C8/0x3C9 read verdict wording, 0x24 bit-1 clock use).
