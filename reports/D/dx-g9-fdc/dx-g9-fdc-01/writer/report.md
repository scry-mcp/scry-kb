SLICE

dx-g9-fdc-01, dictionary `fdc` (8 listed entries), written into
`/Users/marcos/.local/state/scry/kb-groups/lanes/dx-g9-fdc/pkg/knowledge_rows/fdc.json`.

WRITTEN

8 of 8: `fdc:register:0x00`, `fdc:register:0x01`, `fdc:register:0x02`, `fdc:register:0x04`,
`fdc:register:0x05`, `fdc:register:0x07`, `fdc:register:0xBE`, `fdc:register:0x4BE`.
50 rows (27 doc, 23 dosbox-x: 11 differs, 8 extra, 4 place), 24 `agrees` closures, 64 quotes.
Entry 0x04 covers the MSR read and the DSR write at the same offset; 0x07 covers the DIR read
and the CCR write; the entries are single keys, so no `merged.tsv`.

NOT WRITTEN

None.

CHECK

- `fdc`: `rows check` exit 0 (measured after the audit fixes; `--partial` also 0 before them).
  Final line: `TOTAL entries 8, items 348, open 0, faults 0`.

DOCUMENTS

- Found and added: Intel 82077SL CHMOS single-chip floppy disk controller, order 290410-001,
  May 1991 (bitsavers.org `_dataSheets`, mirror copy on ftp.mirrorservice.org). PDF and
  `pdftotext -raw` 26.10.0 capture in `~/.local/state/scry/documents/`, row added to
  `pkg/knowledge_index/datasheets.json`; class `maker-datasheet`, text `ocr`. It documents the
  registers of 0x00 to 0x07 including the PS/2 and Model 30 modes DOSBox-X implements.
- Not found, `source: emulator` with `searched` for 0xBE and 0x4BE: no register-level NEC
  PC-98 floppy interface document in the five places. The PC-9800 Series Technical Data Book
  HARDWARE 1993 (archive.org) does give 00BEH as a mode-change write and a mode-status read,
  but its OCR table is garbled and it never names 04BEH; it is a candidate for
  `unreadable.txt`, which this slice did not edit.
- NEEDS-OCR: none.

OLD ENTRY WRONG

There is no old dictionary file for `fdc` (the folder held only `callees.json`); the list came
from `entries.tsv`, so the comparison is against `candidates.md`:

- `candidates.md` lists the PC-98 handler's offsets 0x02 and 0x04 as if they belonged to the
  AT register map; they are offsets from the PC-98 base (0x90/0xC8), so they are not evidence
  for entries 0x02 and 0x04. Only the two absolute ports 0xBE and 0x4BE are.
- It names "0x04 Data Rate Select" and "0x07 Configuration Control Register" as extra rows;
  both are the write direction of entries 0x04 and 0x07, so they were folded in rather than
  written as separate entries (the listed keys have no `access`).

QUESTIONS

None. Two judgement calls worth naming: rows were kept within 30 words by leaving out, not
softening, doubtful detail; the Intel capture prints `ROM`, `TRKO`, `DRO` and `OSR`, and where
a name mattered the row says so (`RQM, printed ROM in the capture`, `DRQ (printed DRO)`),
while `TRK0` and `SEL0`/`EN0` were read as digits without a remark.

CALLEES

None added or changed. Every DOSBox-X region is declared as a line span, so no call is listed
and the callee table was not consulted.