SLICE core-sound-01 (lane core-sound): `rows check --partial` ends at exit 0 for all three dictionaries; `review-<dictionary>.txt` regenerated in the slice folder.

CLOSED (open `state` and `lookup` items at the start of this run): none.

| Dictionary | Open items found | Closed by a new row | Closed by a note | Closed by a closure | Exit |
|---|---|---|---|---|---|
| ymopl-device | 0 | 0 | 0 | 0 | 0 |
| ym3812 | 0 | 0 | 0 | 0 | 0 |
| ymf262 | 0 | 0 | 0 | 0 | 0 |

Verified, not assumed: the tool's own listing with the committed document table (before any edit) reported open 0 and faults 0 on every entry, and the final three `rows check --partial` runs print `open 0, faults 0` with rc=0.

BLOCKER FOUND AND FIXED (one line, outside the dictionaries): the document table could not load at all, so every dictionary died at `INVALID: datasheets.json: 'SN76494.raw.txt' has a 'url' and a different 'archive' URL`. An OCR pass finished at 23:17 added two rows to `lanes/core-sound/pkg/knowledge_index/datasheets.json` and that row carried the same URL twice, which `quote._datasheet` refuses. I replaced the `archive` value of that one row with the Internet Archive's snapshot of the same file (`https://web.archive.org/web/20241220025416/https://www.vgmpf.com/Wiki/images/9/9c/SN76494_-_Manual.pdf`), checked with curl at 200 against a control path that answered 404, and made the identical change in the worktree copy the tool reads (`/Users/marcos/Code/scry-core-knowledge/src/scry_core/knowledge_index/datasheets.json`, uncommitted change from the same OCR pass). No dictionary entry, row or closure was touched; no commit.

Files: `review-<dictionary>.txt` rewritten, `check-<dictionary>.txt` now holds the real green output, `fixup/chk-<dictionary>.txt` the copies, `fixup/diagnose.py` the read-only listing used while the table was invalid.

QUESTIONS: none about an item the tool should not owe. The one thing to raise is the row above: an OCR pass that writes a document row with `url` and `archive` equal makes the whole table unparseable and stops every writer in the lane, not just the dictionary that cites it.