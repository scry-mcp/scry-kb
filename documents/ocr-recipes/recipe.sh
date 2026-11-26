#!/bin/bash
# usage: recipe.sh <name>   (reads <name>.orig.pdf, writes <name>.pdf and <name>.raw.txt in the documents folder)
set -euo pipefail
D="$HOME/.local/state/scry/documents"
cd "$D"
export TESSDATA_PREFIX="$D/tessdata-best"
nice -n 10 ocrmypdf --force-ocr --deskew --jobs 4 -l eng --tesseract-thresholding sauvola \
  --output-type pdf "$1.orig.pdf" "$1.pdf"
pdftotext -raw "$1.pdf" "$1.raw.txt"
