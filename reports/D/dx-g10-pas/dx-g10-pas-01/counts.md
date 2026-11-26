# pas, slice dx-g10-pas-01

## Entries

- Written: 28 of 28 (every key of `entries.tsv`).
- Not written: none.
- Merged: none; no listed key is covered by a ranged entry.
- Entries from the official document: 16. Entries that are notes of the emulator: 12
  (0x403, 0x800, 0xC01, 0x2401, 0x4000, 0x4001, 0x7C01, 0xBC00, 0xBC02, 0xEC03, 0xFC00, 0xFC03).

## Rows

- Total: 197 rows, 247 quotes.
- By party: doc 112, dosbox-x 85.
- Doc rows by subject: is 92, write 14, read 4, when 1, reset 1.
- Emulator notes by class: extra 62, differs 20, absent 2, place 1.
- Verdict closures (`agrees`): 5.
- Closures: structure 65, layout 15, agrees 5, parent 4, see-also 1.
- Official lines declared: 598; every one owned by an entry.

## Callees

41 decisions added to `callees.json`, all of them new (no existing decision changed):
39 `engine` for the PAS helpers and the PIC/scheduler calls, and `none:accessor` for
`SB_PAS_IRQPending` and `MIXER_FindChannel`.

## Documents

- Found and added: `PASTECH-DeveloperToolkitReference.raw.txt`, Media Vision's *Pro
  AudioSpectrum Developer's Toolkit Reference*, July 1992. Class `maker-guide`, text `ocr`
  (the PDF's layer was made by Adobe Paper Capture in 2013), capture `pdftotext -raw`
  26.10.0. The PDF and the capture are in `~/.local/state/scry/documents/`; the row is in
  `../knowledge_index/datasheets.json` of this lane.
  - URL: https://www.symphoniae.com/soundcard/MediaVision/SDK/PASSDK_201.zip
  - Archive: http://mtrx.org/mirrors/misc/mindcandydvd.com/pub/misc/Hardware/Media%20Vision/PASSDK_201.zip
    (same zip, same SHA-256).
- NEEDS-OCR: none; the scan has a text layer, though it misreads some glyphs (said in the rows).
- Not documented by it, and so written from the emulator: the MV508 mixer (0x403), the
  16-bit PIO byte (0xC01), the board revision (0x2401), the timeout count and status
  (0x4000/0x4001), enhanced SCSI (0x7C01), wait states (0xBC00), the prescale divider
  (0xBC02), operation mode (0xEC03), board model (0xFC00) and master mode (0xFC03).
- 0x800 is written from the emulator although the toolkit's Appendix F state table names
  B88h the "Audio Mixer Control": it gives no access, bit layout or protocol. That fact is
  recorded in the header's and the entry's `searched`.

## Where the old entry and the lines disagree

- The old names for 0x1400 to 0x1801 are the YM3802's (IVR, RGR, ISR, ICR, register 4/5).
  The document names those offsets the MV101's MIDI Prescale, Timer, Data, Control, Status
  and FIFO Count, and says in so many words that "Yamaha 3802 programming is not covered".
  The entries carry the document's names and the old ones as aliases.
- 0x1003 is "PIT control word" in the old list; the document calls it the Local Timer
  Control Register at 138Bh. Same register, different name.
- 0x801 "IRQ status / clear": the document clears a status bit by writing 0 to it;
  DOSBox-X clears the bits written as 1 (`irq_stat &= ~val`). Written as `differs`.
- 0x801's D5 (PCM left/right flag) is documented as changing during stereo PCM; DOSBox-X
  masks it off on every read.
- 0x1002 "PIT counter 2": the document says PC speaker sounds are generated from the local
  speaker timer; DOSBox-X stores the reload and reads it back, but nothing clocks the
  counter and the speaker is not routed through the card.
- 0xC00 "PIO sample data": the document describes direct-mode samples; DOSBox-X reads 0xFF
  and stores nothing on a write.
- 0xC02's D4 (DAC/ADC) and D3-D0 (mixer routing) are stored but change nothing in DOSBox-X.
- 0x9A01: the document accepts board IDs BCh through BFh; DOSBox-X stores only the ID and
  uses it later if it is BCh, and the new base takes effect on a later 0x8000 write.
- 0x1003: the document's prose gives the sample rate timer square wave and the buffer
  counter rate generator, while its table gives the two the other way round; the row says so.
