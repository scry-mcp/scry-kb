He terminado la slice. El informe va debajo en el formato que fija el mandato, con las comprobaciones citadas.

SLICE
dx-g10-imfc-01, lane dx-g10-imfc, dictionary `imfc` (kind `register`, scope `imfc`), emulator declared: dosbox-x.

WRITTEN
22 entries, covering all 28 listed keys:
- `imfc:register:0x00`, `0x01`, `0x02`, `0x03`, `0x04`, `0x05`, `0x06`, `0x07`
- `imfc:register:0x08..0x0B` (one ranged entry for listed keys 0x08, 0x09, 0x0A, 0x0B)
- `imfc:register:0x0C..0x0F` (one ranged entry for listed keys 0x0C, 0x0D, 0x0E, 0x0F)
- `imfc:register:0x10`, `0x11`, `0x12`, `0x14`, `0x18`, `0x19`, `0x1B`
- `imfc:register:0x20..0x27`, `0x28..0x2F`, `0x30..0x37`, `0x38..0x3F`, `0x40..0x4F`

113 rows (39 `doc`, 74 `dosbox-x`), 183 quotes. `merged.tsv` holds one line: the listed key `0x20..0x2F` is recorded against the covering entry `0x20..0x27`, because the source splits that block in two and the same list names `0x28..0x2F` separately.

NOT WRITTEN
None. The twelve OPP register entries are written as `source: emulator`, with the five `searched` places, since no YM2164 datasheet is published; the card's sixteen ports are `official` against IBM's technical reference.

CHECK
- `rows check --partial <dictionary>` for `imfc`: exit 0 (TOTAL entries 22, items 541, open 0, faults 0; official lines 293, all owned or closed).
- `rows check <dictionary>` (without `--partial`): exit 0, same totals.
- `rows review` exit 0; its output is `review-imfc.txt` in the slice folder.

DOCUMENTS
- Found and added: IBM PC Music Feature Technical Reference, first edition, March 1987 (archive.org item `ibm-pc-music-feature-technical-reference`). Class `maker-guide`, text `ocr`, capture `IMFC-TechnicalReference.raw.txt` made with `pdftotext -raw` 26.10.0; the PDF and the capture are in `~/.local/state/scry/documents/`, and the row is in the lane's `knowledge_index/datasheets.json`. It documents the card's ports and its voice-parameter model, not the OPP's register numbers.
- NEEDS-OCR: none. The chip is not in `unreadable.txt`.

OLD ENTRY WRONG
- The list's key `0x20..0x2F` is titled "RL enable, feedback, operator connection (per channel)" and overlaps the same list's `0x28..0x2F` (key code). The source's `switch (r & 0x18)` shows 0x20..0x27 is RL/FB/CON and 0x28..0x2F is the key code, so the entry was written 0x20..0x27 and the overlap recorded in `merged.tsv`.
- The list has no key for 0x50..0x5F although the OPP's DT1/MUL block runs 0x40..0x5F; the entry 0x40..0x4F covers only the listed half.
- `candidates.md` (the local model's pointer) repeats the YM registers 0x08/0x09/0x0F as if they were card addresses; on the card those addresses are the TCR and TSR images, and the OPP's 0x08/0x09/0x0F are reached through the card's Z80, not by a host port. The lines of `imfc.cpp` show both.

QUESTIONS
None. No rule of the check blocked a row I believe right.

CALLEES
22 decisions added to `callees.json`, none changed: `readPort0/1/2`, `getValue` `none:accessor`; `writePort0/1/2`, `setValue`, `clearAllData`, `updateInterruptLines`, the four `setGroup*` helpers, `set_connect`, `refresh_EG`, `envelope_KONKOFF` `writes`; `readCounterByte`, `writeCounterByte` `open`; `IMF_LOG` `none:log`; `SDL_LockMutex`, `SDL_UnlockMutex` `none:libc`.

One read-only audit (`opt-postwork-auditor`, sonnet) ran over `rows review`; of its seven findings I confirmed and fixed six and reworded the seventh (the OPP 0x20..0x27 pan mapping now names `pan[channel*2]` and `pan[channel*2+1]` instead of left/right, which the cited lines do not say). The byte-order finding was real and material: DOSBox-X's `writeCounterByte` stores the first byte written as the high half, and the three counter rows now say so.