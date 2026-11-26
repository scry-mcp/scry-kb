#!/bin/bash
set -euo pipefail
D="$HOME/.local/state/scry/documents"
cd "$D"
export TESSDATA_PREFIX="$D/tessdata-best"
nice -n 10 ocrmypdf --force-ocr --deskew --jobs 4 -l eng --tesseract-thresholding sauvola --tesseract-pagesegmode 6 \
  --output-type pdf SegaGenesis-SoftwareManual.orig.pdf SegaGenesis-SoftwareManual.psm6.pdf
pdftotext -raw SegaGenesis-SoftwareManual.psm6.pdf SegaGenesis-SoftwareManual.psm6.raw.txt
