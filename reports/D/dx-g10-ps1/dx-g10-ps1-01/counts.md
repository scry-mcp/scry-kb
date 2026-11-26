# ps1_sound, slice dx-g10-ps1-01

## Entries

- Written: 6 of 6 (0x200, 0x202, 0x203, 0x204, 0x205, 0x206). None left unwritten, none merged.
- No `merged.tsv`: the six keys are six registers, each documented on its own.

## Rows

- 49 rows: 29 `doc`, 20 `dosbox-x`.
- `doc` rows by subject: 11 `read`, 10 `write`, 8 `is`.
- Official lines declared and owned: 89, none left unowned.
- Quotes: 74 over two sources (the IBM capture, `src/hardware/ps1_sound.cpp`).

## Verdicts (dosbox-x)

- `agrees` closures: 3 (0x200 write, 0x202 bits 2 and 3).
- `differs` notes: 15.
- `absent` notes: 4.
- `unfollowed` closures: 1 (0x205 write, through the SN76496 core).
- `extra` notes: 1 (the status byte is rebuilt, not stored).
- Every `doc` row whose subject is not `is` carries a verdict; no row carries two classes.

## Callees added to `callees.json`

- `dosbox-x:PS1SOUND_CalcStatus` -> `open` (its body is a region of 0x202).
- `dosbox-x:PIC_ActivateIRQ` -> `writes`.
- `dosbox-x:PS1DAC_Reset` -> `writes`.
- `dosbox-x:FillUp` -> `engine`.
- `dosbox-x:write` -> `engine` (the MAME SN76496 core; named in the header's `engine`).
No existing decision was changed.

## Documents

- Found and used: IBM PS/1 Technical Reference, first edition, P/N 57F1970 (ftp.oldskool.org
  mirror, byte-identical copy at ftp.infania.net), class `maker-guide`, text `ocr`.
- Added to `pkg/knowledge_index/datasheets.json`; capture
  `IBM-PS1-Technical-Reference-57F1970.raw.txt` and PDF in `~/.local/state/scry/documents/`,
  made with `pdftotext -raw` 26.10.0.
- NEEDS-OCR: none.

## Checks

- `rows check --partial`: exit 0, after the audit fixes.
- `rows check` (whole dictionary): exit 0, after the audit fixes.
