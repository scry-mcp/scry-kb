Trabajo cerrado. El diccionario queda cerrado y verde; el informe va en el formato fijo que pide el mandato.

SLICE
`dx-g8-vmisc-01`, lane `dx-g8-vmisc`, dictionary `vmisc` (file `pkg/knowledge_rows/vmisc.json`), emulator `dosbox-x`. Slice folder holds `review-vmisc.txt`, `counts.md`, `times.tsv`, `merged.tsv`.

WRITTEN
5 written entries covering all 22 listed keys: `vmisc:register:0x3B0..0x3B7` (7 rows; covers `0x3D0..0x3D7` through `merged.tsv`), `vmisc:register:0x3BA` (12 rows; covers `0x3DA`), `vmisc:register:0x3C2` (15 rows; covers `0x3CC`), `vmisc:register:0x3C8` (3 rows), `vmisc:register:0x3CA` (3 rows). 40 rows: 21 `doc`, 19 `dosbox-x`; notes by `vs`: 12 `extra`, 5 `differs`, 1 `place`, 1 `absent`; verdicts: 10 `agrees`, no `unfollowed`.

NOT WRITTEN
None. `slice_complete.py` over `entries.tsv` with `merged.tsv`: all entries written (exit 0).

CHECK
`rows check --partial vmisc.json`: exit 0. `rows check vmisc.json` (whole, no partial): exit 0. `rows review` exit 0. One read-only audit (`opt-postwork-auditor`, sonnet) over the review returned 10 findings; each was re-read against the cited lines and all that stood were fixed (EGA-only 03CA handler; the retrace interrupt raised on EGA only; the "removes" hedge; the two omitted render-on-demand conditions; three quotes that did not carry the clause they were cited for; two OCR glyphs; one sentence asserting a registering half it did not quote). The dictionary still exits 0 after the fixes.

DOCUMENTS
Found: IBM Personal System/2 Hardware Interface Technical Reference, Video Subsystems (Sept 1992, first edition), maker-guide, text layer, `pdftotext -raw` 26.10.0. The capture `PS2-Video-Subsystems.raw.txt` was already in `~/.local/state/scry/documents/`; nothing downloaded, nothing OCR'd. Added: its row to `pkg/knowledge_index/datasheets.json`. No NEEDS-OCR.

OLD ENTRY WRONG
- `0x3B0`, `0x3B2`, `0x3B6` are named "DAC data (VGA/CGA)": the document gives no DAC there (the DAC is at 03C6-03C9), and on the VGA build DOSBox-X registers nothing at those ports; only offsets 4 and 5 of the block are registered.
- `0x3C8` is named "EGA status (read, returns 0x10)": the document lists 03C8 as the Video DAC palette's write address register, read/write. The 0x10 is DOSBox-X's non-VGA stub, not an EGA status register.
- `0x3B4`/`0x3B5` say "freed VGA_UnsetupMisc line 232/234": `VGA_UnsetupMisc` frees 0x3b4/0x3b5 and 0x3d4/0x3d5 unconditionally (lines 232-235, 244-247), not the selected pair.
- `0x3DA` says "Tseng ET3K/4K bits 4-5/7": the code computes bit 7 only (`retval ^= ((retval & 8u) ^ 8u) << 4u`); bits 4-5 are only in the source's comment.

QUESTIONS
- The register rule `_required` demands both an `is` row and a read/write row, so a port the document only lists (03C8, 03CA) needs two doc rows quoting the same one line with near-identical sentences: `0x3C8` rows 1 and 2, `0x3CA` rows 1 and 2.
- An `agrees` cannot cite a port-registration call: `IO_RegisterReadHandler` and its kin are `engine` in the table and `_effect` counts no engine call, so a row about where a port is registered can only be `is` (no verdict owed) or `unfollowed`. Rows 2 and 3 of `0x3B0..0x3B7` are `is` for this reason, and the registration itself is stated as an `extra` note.

CALLEES
Added, none changed: `IO_RegisterWriteHandler`, `IO_RegisterReadHandler`, `IO_FreeWriteHandler`, `IO_FreeReadHandler`, `VGA_StartResize`, `VGA_RenderOnDemandUpTo` as `engine` (the first two also in the header's `engine` list); `DISP2_Active` `none:accessor`; `vsync_poll_debug_notify` `none:log`.