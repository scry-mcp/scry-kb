# vdac slice dx-g8-vdac-01: what was written

## Entries

Written, four of four from `entries.tsv`:

- `vdac:register:0x3C6` PEL mask
- `vdac:register:0x3C7` PEL read address (with the DAC state read)
- `vdac:register:0x3C8` PEL write address
- `vdac:register:0x3C9` PEL data

Not written: none.

## Rows

- `doc` rows: 21
- `dosbox-x` notes: 17 (16 `extra`, 1 `differs`)
- by subject: `write` 20, `read` 9, `is` 9

## Verdicts

- closures `agrees`: 13
- closures `parent`: 5
- closures `unseen`: 4
- closures `structure`: 3
- notes `differs`: 1
- notes `extra`: 16

## Callees

Added two decisions to `callees.json`:
`dosbox-x:VGA_StartResize` = `engine`, `dosbox-x:VGA_RenderOnDemandUpTo` = `engine`.
No existing decision was changed.

## Documents

Found, captured and added to the package's document table
(`pkg/knowledge_index/datasheets.json`): IBM Personal System/2 Hardware
Interface Technical Reference, Video Subsystems, September 1992
(S42G-2193-00), bitsavers copy with the mirrorservice archive copy;
`maker-guide`, text layer `ocr`, captured with `pdftotext -raw` 26.10.0.
Capture: `~/.local/state/scry/documents/IBM-Video-Subsystems-Sep92.raw.txt`.

NEEDS-OCR: none. The OCR text layer makes the prose quotable; the figure
that lists the DAC registers garbles two addresses (`03ca`, `03CS`), so the
rows quote the clean register overview and the prose instead, and row 1 of
0x3C6 says the capture shows the mark as RIW.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `review-vdac.txt`.
Eleven findings; each read against the lines. Two were confirmed and fixed
without change to the rows' class: the MCGA half of the 0x3C6 write path
(reg02 is VGA-only) and the missing condition on the 0x3C6 palette update.
The rest were fixed by re-quoting or re-splitting rows: the 0x3C9 undefined
sentence split to the half its own quoted lines hold, the 0x3C8 two-address
sentence split into its own row, the 0x3C9 six-bit clauses dropped from the
rows whose cited code does not show them (the `differs` note on row 4 keeps
that subject), the read notes of 0x3C6 and 0x3C8 merged into their `read`
rows as `agrees`, and the conditions of the changed-mask, palette-refresh
and blue-byte notes added to their quotes.

## Check

`rows check --partial vdac.json`: exit 0 (`TOTAL entries 4, items 142, open 0,
faults 0`).
`slice_complete.py`: `all entries written`, exit 0.
