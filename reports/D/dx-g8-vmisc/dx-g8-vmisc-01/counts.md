# vmisc slice dx-g8-vmisc-01

## Entries

Written: 5, covering all 22 listed keys.

| Entry | Covers | Rows |
|---|---|---|
| vmisc:register:0x3B0..0x3B7 | 0x3B0..0x3B7 (8 listed keys) and, via merged.tsv, 0x3D0..0x3D7 (8) | 7 |
| vmisc:register:0x3BA | 0x3BA and, via merged.tsv, 0x3DA | 12 |
| vmisc:register:0x3C2 | 0x3C2 and, via merged.tsv, 0x3CC | 15 |
| vmisc:register:0x3C8 | 0x3C8 | 3 |
| vmisc:register:0x3CA | 0x3CA | 3 |

Not written: none.

Merged in `merged.tsv`: 0x3CC into 0x3C2, 0x3DA into 0x3BA, 0x3D0..0x3D7 into
0x3B0..0x3B7. The document gives one sentence for the CRT controller address and data ports of
both blocks (the I/O address bit picks the block) and one sentence for the status register at
hex 03DA or 03BA, so each pair is one entry rather than one entry per key.

## Rows

- Rows: 40. By party: 21 `doc`, 19 `dosbox-x`.
- Quotes: 55.
- Emulator notes by `vs`: 12 `extra`, 5 `differs`, 1 `place`, 1 `absent`.
- Verdict closures: 10 `agrees`. No `unfollowed`.
- Closures other than verdicts: 12 `structure`, 4 `layout`.

## Callees

Decisions added (none changed):

- `dosbox-x:IO_RegisterWriteHandler`, `IO_RegisterReadHandler`, `IO_FreeWriteHandler`,
  `IO_FreeReadHandler`: `engine`.
- `dosbox-x:VGA_StartResize`, `VGA_RenderOnDemandUpTo`: `engine` (also named in the header's
  `engine` list).
- `dosbox-x:DISP2_Active`: `none:accessor`.
- `dosbox-x:vsync_poll_debug_notify`: `none:log`.

## Documents

Found: IBM Personal System/2 Hardware Interface Technical Reference, Video Subsystems
(September 1992), first edition, maker-guide, text layer, captured with `pdftotext -raw`
26.10.0. The capture `PS2-Video-Subsystems.raw.txt` already sat in `~/.local/state/scry/documents/`;
no download was needed.

Added: its row to `pkg/knowledge_index/datasheets.json` (the package's document table). The
same PDF and capture are also present under other names in the documents folder
(`IBM-Video-Subsystems-Sep92.raw.txt`, `IBM-VideoSubsystems-42G2193.raw.txt`,
`IBM-PS2-Video-Subsystems-42G2193.raw.txt`); one name is used here, the one sibling dictionaries
of the same lane already quote.

NEEDS-OCR: none.

## Check

`rows check --partial vmisc.json`: exit 0. `rows check vmisc.json` (whole): exit 0.
`slice_complete.py` over entries.tsv with merged.tsv: all entries written, exit 0.
