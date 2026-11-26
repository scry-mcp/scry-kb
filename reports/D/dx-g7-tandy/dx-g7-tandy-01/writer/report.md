Slice complete.

```
SLICE
dx-g7-tandy-01 (lane dx-g7-tandy), dictionary tandy, emulator dosbox-x.

WRITTEN
7 entries, 56 rows (29 doc, 27 dosbox-x):
  0xC0            SN76496 sound port
  0x1E0           SN76496 alias at 01E0h            (source: emulator)
  0x1E4..0x1E7    DAC alias at 01E4h                (source: emulator)
  0xC4            Tandy DAC mode register
  0xC5            Tandy DAC control
  0xC6            DAC frequency low
  0xC7            DAC freq high and volume
Verdicts: 9 differs, 6 absent, 6 agrees closures, 5 extra, 7 place.

NOT WRITTEN
None. The listed key 0x01E4 is written as the range 0x1E4..0x1E7, which holds it, so no
merged.tsv line is owed.

CHECK
tandy.json, `rows check --partial`: exit 0 (faults 0 on every entry, open 0).

DOCUMENTS
Found and added: Tandy 1000 SL Technical Reference Manual (Tandy, maker-guide), from the TVDog
archive (sltech.zip), a PDF with a 2004 Acrobat Capture text layer. Capture made with
pdftotext -raw 26.10.0; PDF and capture in ~/.local/state/scry/documents/; its row in
pkg/knowledge_index/datasheets.json. The TI SN76494/SN76496 datasheet was already in the table
and is cited for the 76496 data format. No archive copy of the SL manual exists (Wayback has no
snapshot of the file, the zip or its index); the table row's `archive` URL is the archived TVDog
index page that lists it, and the row says nothing it cannot back. NEEDS-OCR: none.

OLD ENTRY WRONG
The old dictionary's naming of 0x1E4 as a "DAC block" that a real machine has is misleading: no
document names 0x1E4, and DOSBox-X installs TandyDACWrite there but the handler switches on the
port number with cases for 0xC4-0xC7 only, so a write to 0x1E4-0x1E7 changes nothing. Recorded as
an `extra` note rather than as a port that works.
The list (Ralf Brown) gives 0xC0 only as the PCjr's generator; the Tandy 1000's ports come from
the SL manual, and the manual's two tables disagree on C4 bits 5-7 (I/O map: 5=EOP, 6=sync,
7=extra divide; PSSJ table: 5=sync, 6=extra divide, 7=reserved). I wrote the rows on the PSSJ
table, whose bit-order line is explicit, and did not declare the I/O map's C4 block as
programming model. A later reader should settle which table is right against silicon.

QUESTIONS
1. An `absent` note must cite a whole body inside a declared region, which forces the function
   to be a region, whose items then all need closing; the only way through is a `structure`
   closure over the whole function, which "closes" lines no row speaks of. That rule pushes a
   writer to declare a closure that says nothing. Row blocked: 0xC4 D5/D6/D7.
2. An emulator note may not quote a document's line (`a row quotes its own party only`), so a
   note that contrasts both parties cannot show the document line it departs from; it cites the
   doc row's number instead. Row blocked: 0xC7 D5 (the 32x frequency).

CALLEES
Added, each `engine`: dosbox-x:TandyDACModeChanged, dosbox-x:TandyDACDMAEnabled,
dosbox-x:TandyDACDMADisabled.
Not changed, but stale: the table already holds `dosbox-x:TandyDAC_Handler open`; no function of
that name exists at the pin (the handler is `TandyDACWrite`), so the line is dead and should be
retired by whoever owns the table.

Files in the slice folder: review-tandy.txt, counts.md, times.tsv.
```