SLICE: core-sound-03 (lane core-sound), 18 entries listed.

WRITTEN: 0. I created no dictionary and touched no file in the chips folder.

NOT WRITTEN: all 18, because both chips have only scanned datasheets with no text layer, so the mandate says NEEDS-OCR.
- sn76496-device (`chip:device:sn76496`) and sn76496 (`0x00` to `0x07`), 9 entries.
- saa1099-device (`chip:device:saa1099`) and saa1099 (`0x00..0x05`, `0x08..0x0D`, `0x10..0x12`, `0x14`, `0x15`, `0x16`, `0x18..0x19`, `0x1C`), 9 entries.

CHECK: not run, since no dictionary was touched. The audit and `review-<dictionary>.txt` do not exist for the same reason.

DOCUMENTS:
- Added to the table: none.
- Found, kept, not captured, in `~/.local/state/scry/documents/`:
  - `SAA1099.orig.pdf`, the Philips data sheet 493200, 16 pages, one 300 dpi image per page.
  - `SN76494.orig.pdf`, the TI SN76494/SN76496 manual, 8 pages, CCITT images.
- `SN76489AN.orig.pdf` was already kept by slice core-sound-02, and I did not touch it.
- I checked each with `pdftotext -raw`. SAA1099 gives 2 lines, which are the DatasheetCatalog banner, and SN76494 gives 8 bytes. `pdfimages -list` shows page-sized images on both. The archive.org copy of the SAA1099 is the same bytes as the file I downloaded.
- Other places I tried, with no text-layer copy:
  - bitsavers: no SAA or SN7649 file in its component folders.
  - whtech ftp: login refused (530), and its http path gives a 404.
  - datasheetspdf.com: the host does not resolve.
  - archive.org: only the SAA1099 item above.
- NEEDS-OCR SAA1099 https://www.worldofsam.org/sites/default/files/dl-02/493200_DS.pdf (same file: https://archive.org/details/saa-1099-493200-ds)
- NEEDS-OCR SN76496 https://www.vgmpf.com/Wiki/images/9/9c/SN76494_-_Manual.pdf (SN76494/96 family manual). The same chip's SN76489AN scan is already reported by core-sound-02.
- Neither chip is in `unreadable.txt`, so I did not treat them as `source: emulator`.

OLD ENTRY WRONG: none, since I read no code.

QUESTIONS: none about the check. One question for the coordinator: once these two scans are OCR'd (the `ocr-recipes` folder exists), this slice and the three sn76496 entries core-sound-02 left unwritten can be re-run together.

CALLEES: none added or changed.

Files in the slice folder: `counts.md` and `times.tsv`.