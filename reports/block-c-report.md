# Block C: the shared chips. Close report, night of 2026-11-23/24

The one content blocker of the base, closed.

## What closed

The four dictionaries the core-sound slice had left unwritten, 18 entries, all served:

- `sn76496` 8 entries, `sn76496-device` 1, `saa1099` 8, `saa1099-device` 1.
- Every one of the 21 dictionaries of scry-core ends `rows check --partial` at exit 0.
- The base of the tree: **21 dictionaries, 149 entries, 149 served**, no changed seal, no load
  fault.

## The method

Both chips had only scans with no text layer, so the slice had stopped at `NEEDS-OCR` with the
two PDFs kept. This night:

- `ocrmypdf` (17.14.2) added a text layer to each (`SAA1099.orig.pdf`, Philips data sheet
  493200, 16 pages; `SN76494.orig.pdf`, the TI SN76494/SN76496 manual, 8 pages), and
  `pdftotext -raw` made the captures (588 and 372 lines). The descriptive sections and the
  attenuation and noise tables come out line for line; some pinout and register-map glyphs are
  damaged, so the writer quoted the readable lines and marked the damaged words as damaged.
- Both captures and their URLs entered scry-core's `knowledge_index/datasheets.json` with the
  hash of the PDF and of the capture, `text: ocr`.
- The writer wrote 18 of 18 (92 rows: 86 doc, 6 emulator notes, 37 `agrees` closures) from the
  capture; the reader returned 11 of 124 rows and the corrector fixed them; the slice closed
  rc 0.
- Cost: **0.53 USD** (writer 0.26, reader 0.17, corrector 0.10); the OCR is local and free.

## The one open verification

The tree's battery passes ruff, mypy and mypy-win32 and 4,571 tests. Its coverage floor reads
**99.36 against 99.44** because six window tests skipped with no desktop session (the screen is
off); the same suite read 99.49 with the display on, and no code changed in this block. Rerun
`uv run pytest -q` in the tree in the morning with the display, and the floor is judged then.

## For the owner's QA

- `~/.local/state/scry/kb-groups/rows.sh review
  /Users/marcos/Code/scry-core-knowledge/src/scry_core/knowledge_rows/chips/saa1099.json` (and
  `sn76496.json`): each row with the text of its OCR'd lines.
- The captures are in `~/.local/state/scry/documents/`; the OCR'd PDFs beside the originals.
- The two chips' dictionaries named `source: official`; the damaged words are stated as damaged,
  not guessed.
