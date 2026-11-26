SLICE
mame-e2-sound-12, dictionary `scsp`, lane mame-e2-sound (emulator: mame).

WRITTEN
22 entries, all of the slice's list:
`scsp:register:0x00..0x01:write` (KEYON), `0x10..0x11` (pitch), `0x0A..0x0B` (RR/DL), `0x12..0x13` (LFO), `0x400` (MVOL), `0x402..0x403` (RBL/RBP), `0x406..0x407` (MIDI TX), `0x408..0x409` (MSLC), `0x414..0x415` (DMEA high/DRGA), `0x416..0x417` (DTLG/DDIR/DGATE/DEXE), `0x418..0x419` (timer A), `0x41A..0x41B` (timer B), `0x41C..0x41D` (timer C), `0x41E..0x41F` (SCIEB), `0x420..0x421` (SCIPD), `0x422..0x423` (SCIRE), `0x424..0x429` (SCILV0-2), `0x42A..0x42B` (MCIEB), `0x42C..0x42D` (MCIPD), `0x42E..0x42F` (MCIRE), `0x404..0x405:read` (MIBUF), `0xBF0` (DSP start).
71 rows (59 doc, 12 mame); 22 rows owe a verdict, 17 closed `agrees` (20 closures), 5 by a `differs` note (0x402 r2, 0x418 r3, 0x420 r2, 0x422 r2, 0x404 r2). `0xBF0` is an entry `source: emulator`.

NOT WRITTEN
None.

CHECK
- `rows check --partial scsp.json` → exit 0 (410 items, 0 open, 0 faults)
- `rows check scsp.json` → exit 0 (241 official lines, all owned)
- `slice_complete.py` → exit 0 (all listed keys written)

DOCUMENTS
Found and added: Sega Saturn SCSP User's Manual, doc. ST-77-R2-052594 (Sega Enterprises, 1994), 107 captured pages, text layer, `pdftotext -raw` 26.10.0. PDF `e4e02013…`, capture `30296f6e…`; the archive.org copy (item 237-r-1, `77-r2.pdf`) is byte-identical to the primary. Row added to `pkg/knowledge_index/datasheets.json`; PDF and capture in `~/.local/state/scry/documents/`. No NEEDS-OCR. The manual defines no DSP start register, so `0xBF0` is `source: emulator` with `searched` filled (bitsavers Yamaha folder lists 29 PDFs, none for the YMF292; yamaha.com and archive.org full-text found nothing; datasheetarchive answered 404).

OLD ENTRY WRONG
1. The old common-control keys are offsets inside the block (0x0, 0x2..0x3, …), not machine addresses, and they collide with the slot registers (its `0x0` MVOL against its `0x0..0x1` KEYON). Manual Figure 4.1/4.3 and MAME's `w16` place the block at 0x400..0x42F, so the 18 global entries are keyed there; every listed key is mapped in `merged.tsv`.
2. Its `0x4..0x5 MIDI RX FIFO` is marked `:write`; the manual marks MIBUF `(R)` and MAME handles the register only in `UpdateRegR` case 4/5. Written as `read`.
3. It names DMEA high (0x414) and DRGA but omits DMEA low at 0x412, which the manual defines as `DMEA[15:1]`.

QUESTIONS
1. Key spelling against `slice_complete`. `rows check` requires the canonical hex spelling `0xBF0`, while `slice_complete.py` matches the listed key as an exact string; the slice lists `0xbf0`, so the key could not be both canonical and "written". I recorded `scsp  0xbf0  0xBF0` in `merged.tsv`, a key mapped to itself in another case. The rule I believe is wrong is the exact-string match in `kb_resolve.covering` for a point key; the row it blocks is the `0xBF0` DSP start entry.

CALLEES
24 decisions added to `callees.json` (542 → 566):
- `writes`: Compute_LFO, CheckPendingIRQ, MainCheckPendingIRQ, ResetInterrupts, exec_dma, Start, StartSlot, StopSlot
- `engine`: m_main_irq_cb, set_output_gain
- `none:accessor`: Step, Get_DR, DecodeSCI
- `none:macro`: MVOL, RBL, RBP, KEYONEX, KEYONB, RR, DL, SCILV0, SCILV1, SCILV2
- `none:log`: popmessage
No existing decision was changed.

Also written in the slice folder: `review-scsp.txt` (rows review), `merged.tsv`, `counts.md`, `times.tsv`. One read-only audit (opt-postwork-auditor, sonnet) was run over the review; all 11 findings were verified by reading and the standing ones fixed (MIDI status flags restated as `differs`, SCIRE timer re-raise as `differs`, TIMA=255 as `differs`, SCI level mapping cited through `DecodeSCI`, plus quote-boundary fixes), after which every check was re-run green.