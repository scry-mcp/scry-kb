SLICE
dx-g7-sblaster-01, lane dx-g7-sblaster, dictionary `sblaster`, emulator DOSBox-X. Earlier passes had written 23 entries; I read all of them against the lines the tool prints for their rows and against the pinned DOSBox-X source, wrote the entry that was still owed, ran the one audit, and left the folder's records current.

WRITTEN
24 entries covering all 28 listed keys: 0x00, 0x02, 0x04, 0x05, 0x06, 0x08, 0x0A, 0x0C, 0x0E, 0x0F, 0x14, 0x22, 0x26, 0x28, 0x2E, 0x30..0x31, 0x32..0x33, 0x34..0x35, 0x36..0x37, 0x38, 0x388, 0x620, 0xA20, 0xE20.
- New: `0x14` (ESS audio 1 volume), a `source: emulator` entry of DOSBox-X with its `searched` over the five fixed places: a write sets the two 5-bit voice fields only on an ESS AudioDrive and does nothing otherwise; a read returns the top four bits of each field, and 0 otherwise; on a Sound Blaster 2 the same fields are written by mixer register 0x0A.
- Changed after the audit: `0x0A` row 4 and `0x0E` row 4 now name the Reveal SC400 command 0xE6 instead of "the command handler", and quote the case with its card guard; `0x26`, `0x2E` and `0x38` close their read case `structure` instead of folding it into a write row's `agrees`; the header `covers` now names the ESS AudioDrive.

NOT WRITTEN
None.

CHECK
- `sblaster`: `rows check --partial` exit 0; `rows check` exit 0. 24 entries, 463 items, 0 open, 0 faults; 151 official lines, all owned by an entry.
- `slice_complete.py` exit 0: "all entries written".

DOCUMENTS
- Used, already in the lane's table: Creative Labs Sound Blaster Series Hardware Programming Guide (`SBHWPG.raw.txt`, text layer, `pdftotext -raw` 26.10.0, variants SB2/SBPRO/SB16) and E-mu/Creative AWE32/EMU8000 Programmer's Guide rev 1.00 (`EMU8KPGM.raw.txt`, same tool, AWE32).
- Added: none.
- NEEDS-OCR: none. The ESS ES688 data sheet (`https://www.alsa-project.org/files/pub/manuals/ess/688.pdf`) is a four-page image-only scan already listed in `unreadable.txt`; its OCR capture is in no table and cannot be read line for line, so `0x14` names it in `searched` as an emulator entry.
- The five places were checked: MAME's ISA Sound Blaster header cites no document and its mixer has no 0x14 or ESS card; esstech.com has no ES688 page; bitsavers.org/components refused an automated listing (HTTP 403) and a site search found no ESS page; archive.org has only Wayback copies of the same scan; datasheet4u.com offers that same scan and datasheetarchive.com has no ES688 entry.

OLD ENTRY WRONG
- The slice's `entries.tsv` names no old dictionary (its last column is empty), so there was no old entry text.
- The local pointer `candidates.md` disagrees with the list, and the list won: it gives 0x04 as mixer register `MIX_0x04` (DAC volume) where the list's 0x04 is the address port, and it lists a 0x388 read handler (`adlib_gusread`) where the key is the write handler.
- The earlier pass's record called `0x14` NEEDS-OCR, which `unreadable.txt` forbids for this chip; corrected here, and `counts.md` and the check records were rewritten to the current state.

QUESTIONS
1. The one-line, one-region rule leaves a true statement unwritable: lines 1748-1750 and 1871-1873 are the shared field descriptions of several registers but belong to the first entry of each group (`0x22`, `0x30..0x31`), so row 2 of `0x26`, `0x2E`, `0x32..0x33`, `0x34..0x35` and `0x38` says only "is written with the left and right ... fields" instead of stating the width and default. A doc row that could cite a line another entry owns would let those rows say what the document says.
2. An `agrees` may not cite the generic I/O dispatcher: for `0x620` rows 4-5 and `0xA20` rows 3-4 a doubleword access reaches the handler as two word calls (`iohandler.cpp:78-81`, `96-98`), and `rows check` refuses those lines as an `agrees`; the verdicts rest on the handler and the `place` notes state the four-port install, so those rows cannot show how the second word arrives.

CALLEES
None added or changed.