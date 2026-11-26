#!/bin/bash
# 8255A: the bilevel 300 dpi scan carries 6 pt labels, which read right only after oversampling to 450 dpi.
set -euo pipefail
D="$HOME/.local/state/scry/documents"
cd "$D"
export TESSDATA_PREFIX="$D/tessdata-best"
nice -n 10 ocrmypdf --force-ocr --deskew --jobs 4 -l eng --tesseract-thresholding sauvola --oversample 450 \
  --output-type pdf 8255A.orig.pdf 8255A.pdf
pdftotext -raw 8255A.pdf 8255A.raw.txt
