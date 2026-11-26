SLICE dx-g10-pas-01, lane dx-g10-pas, dictionary `pas`, emulator dosbox-x, 28 listed entries.

WRITTEN
28 of 28: 0x9A01, 0x403, 0x800, 0x801, 0x802, 0x803, 0xC00, 0xC01, 0xC02, 0x1000, 0x1001, 0x1002, 0x1003, 0x2401, 0x4000, 0x4001, 0x7C01, 0xBC00, 0xBC02, 0xEC03, 0xFC00, 0xFC03, 0x1400, 0x1401, 0x1402, 0x1403, 0x1800, 0x1801. 16 entries rest on the official document, 12 are notes of the emulator. 197 rows (112 doc, 85 dosbox-x), 247 quotes; 598 declared official lines, all owned.

NOT WRITTEN
None.

CHECK
`rows check --partial pas.json` exit 0, and `rows check pas.json` (whole) exit 0: entries 28, items 957, open 0, faults 0; official lines 598, owned by an entry 598, owned by none 0.

DOCUMENTS
Found and added: `PASTECH-DeveloperToolkitReference.raw.txt`, Media Vision *Pro AudioSpectrum Developer's Toolkit Reference*, July 1992, class maker-guide, text ocr (Adobe Paper Capture layer), pdftotext -raw 26.10.0; PDF and capture in `~/.local/state/scry/documents/`, row in this lane's `knowledge_index/datasheets.json`. Source: PASSDK_201.zip on symphoniae, mirror on mtrx.org (same SHA-256). NEEDS-OCR: none. Undocumented there, so emulator-only: 0x403, 0xC01, 0x2401, 0x4000, 0x4001, 0x7C01, 0xBC00, 0xBC02, 0xEC03, 0xFC00, 0xFC03, and 0x800 (named once in Appendix F, never described).

OLD ENTRY WRONG
- 0x1400-0x1801 were named from the YM3802 (IVR/RGR/ISR/ICR/register 4-5). The lines say those offsets are the MV101's MIDI Prescale/Timer/Data/Control/Status/FIFO Count, and that "Yamaha 3802 programming is not covered". The entries carry the document's names, the old ones as aliases.
- 0x1003 was "PIT control word"; the document calls it the Local Timer Control Register (138Bh).
- 0x801: the document clears a status bit by writing 0; DOSBox-X clears the bits written 1.
- 0x801 D5 and 0x1002: the document has the left/right flag change and PC speaker audio come from the local timer; DOSBox-X masks D5 off and never clocks counter 2.
- 0xC00: the document describes direct-mode PIO samples; DOSBox-X reads 0xFF and stores nothing.
- 0xC02: D4 and the D3-D0 routing bits are stored but change nothing.
- 0x9A01: IDs BCh-BFh are valid in the document; DOSBox-X keeps only BCh's second byte effective, and the base applies later on a 0x8000 write.
- 0x1003: the prose and the table contradict each other on which timer takes square wave; the row says so.

QUESTIONS
1. The `absent`-body rule accepts a function, case, branch or section, so an absent write at an offset that has no case cannot cite the whole write switch. It blocked row 0x1400 A: the note cites the 0x1401/0x1403 arm, and a second note (F) puts the switch's other arms beside it.
2. Whether a state table that only names a register (B88h "Audio Mixer Control") counts as a document that "speaks of it". I kept 0x800 `source: emulator` and recorded the naming in `searched`, since no access or bit is given; the coordinator should confirm or move it to official.

CALLEES
41 decisions added, all new: 39 `engine` for the PAS helpers and the PIC/scheduler calls, `none:accessor` for SB_PAS_IRQPending and MIXER_FindChannel. No existing decision changed. The read-only audit (`opt-postwork-auditor`, sonnet) reported 12 findings; I read each and fixed 11 (labels `extra`→`differs`, mis-statements about D2/D3, the "six" count, the write-scope note, missing quotes for the timer-select and select/clear claims, and the scan's doubtful D0/D1 labels); finding 4 (B88) is the judgement above.