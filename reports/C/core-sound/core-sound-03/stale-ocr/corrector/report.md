SLICE: core-sound-03 (lane core-sound). INVALID: there was nothing to correct.

FIXED: 0.

KEPT: 0.

CHECK: `rows check --partial` was not run on any of sn76496, saa1099-device, saa1099 or sn76496-device, because none of the four files exists. I confirmed this by listing `pkg/knowledge_rows/chips`, which holds only `callees.json`, `ym3812.json`, `ymf262.json` and `ymopl-device.json`. A `find` under `lanes/core-sound` for `sn76496*` and `saa1099*` found nothing.

What happened upstream:
- **Writer:** it wrote 0 of the 18 entries and created no dictionary. Both chips have only scanned datasheets with no text layer, and neither is in `unreadable.txt`, so its report says NEEDS-OCR for both:
  - SAA1099: https://www.worldofsam.org/sites/default/files/dl-02/493200_DS.pdf
  - SN76494/96: https://www.vgmpf.com/Wiki/images/9/9c/SN76494_-_Manual.pdf
- **Reader:** `reader.tsv` holds one `INVALID` line saying the same thing, with 0 rows read.

I wrote `corrections.tsv` with one `INVALID` line instead of leaving it empty, so it can't read as "nothing wrong". I didn't regenerate any `review-<dictionary>.txt`, because there is no dictionary to review.

ALSO CHANGED: nothing.

QUESTIONS: for the coordinator, not the owner. This slice can only be written once the two scans are OCR'd (the writer saw an `ocr-recipes` folder). The writer suggests re-running it together with the three sn76496 entries that core-sound-02 left unwritten.