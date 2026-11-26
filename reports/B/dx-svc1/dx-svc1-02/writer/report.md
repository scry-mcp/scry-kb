SLICE: dx-svc1-02 (dictionary `int2f`, emulator dosbox-x)

WRITTEN: 28 of 28.
- 0x2F/0x46/0x80
- 0x2F/0x4A/0x01, 0x02, 0x10, 0x11, 0x16, 0x17, 0x18, 0x33
- 0x2F/0xB8/0x00, 0x09
- 0x2F/0x43/0x00, 0x10
- 0x2F/0x15/0x00 to 0x0E (15 entries)

NOT WRITTEN: none.

CHECK (I ran it):
- `rows check --partial` on the 28 entries: exit 0 (items 848, open 0, faults 0).
- Same check over the whole `int2f` dictionary, which now holds 56 entries: exit 0.
- Audit: the `opt-postwork-auditor` read `rows review` and reported 20 findings. I checked each against the lines.
- Fixed:
  - the "answers only AH=15h" claim in 0x15/0x00;
  - "tests no other register than AX" in 4A10 and 4A11;
  - "never 15" in 0x15/0x05;
  - 4A17 `in CX`, now `differs`;
  - B800 bits 6, 2, 7 and 1, now `differs`;
  - 5-bytes and 1-byte-per-drive split into their own rows in 0x15/0x01 and 0x15/0x0D;
  - the name cut at 0 or space in 0x15/0x02, now an `extra` note;
  - the "no return registers" rows in 0x15/0x06, 07, 09 and 0A, which now quote their whole section;
  - those rows' emulator verdict in 0x15/0x06, 07 and 0A, now `agrees` with `nothing`;
  - the 0x15/0x08 row, now quoting more lines.
- Left as they were:
  - 4A33 row 8 stays `differs`, which is the form the rules ask for when half the row agrees.
  - 4300 stays `absent`, because the case body has no branch for a missing driver.
  - 4A01 row 7 stays `extra`, with its sentence trimmed. The title says "DOS 5+" but no official line says what happens below DOS 5.
- I did not re-run the audit after these fixes, so they have only the check behind them.
- Files in the slice folder:
  - `review-int2f.txt` (regenerated after the fixes)
  - `counts.md`
  - `times.tsv`
  - `check-int2f.txt`
  - `check-all.txt`

DOCUMENTS: only Ralf Brown's list (INTERRUP.K, INTERRUP.L, INTERRUP.M). Nothing added to the document table. No NEEDS-OCR.

OLD ENTRY WRONG: no contradiction found with the old dictionary. I used its section choices: 4A10 and B809 take the first of two sections with the same key. 4310 takes its first section, not the "Format of XMS driver entry point" table after it.

QUESTIONS:
- `structure` (93 closures) is doing the work of closing the lines of `MSCDEX_Handler` that handle AX=1100h (network redirector check, `dos_mscdex.cpp:1466-1481`). No dictionary entry owns that call. Entries 0x15/0x00, 0x01, 0x05, 0x08, 0x0D and 0x0E close those lines as `structure` without an owner. An owner entry for AX=1100h, or a dictionary-level closure, would be cleaner.
- Every `before` item (a conditional exit ahead of a case) is listed in every case's coverage, and my entries have no honest closure for them except `structure`.
- A verdict cannot cite lines outside the entry's own regions, so any row that needs the `data = PhysMake(es, bx)` line forces the preamble region into that entry.
- `CALLBACK_SCF` is `shared:0x21`, so "CF clear" or "CF set" rows can only be `unfollowed` (15 of them). If it were `writes` they could be `agrees`, but that would also change every other entry that calls it.

CALLEES:
- Decisions added:
  - `open`: DOS_HMA_LIMIT, DOS_HMA_FREE_START, DOS_HMA_CLAIMED, GetDriverInfo, ReadVTOC, IsValidDrive, GetDrives, GetVersion, and `src/dos/dos_mscdex.cpp GetFileName`.
  - `none:log`: DOS_HMA_GET_FREE_SPACE, MSCDEX_LOG.
  - `none:accessor`: GetNumDrives, GetFirstDrive, PhysMake, mem_readb, GetTempBuffer, GetSubUnit, GetFileSystemBase.
  - `writes`: MEM_BlockCopy, and `src/dos/dos_mscdex.cpp mem_writeb`.
  - `engine`: ReadSectors.
- `mem_writeb` and `GetFileName` are overridden only for `dos_mscdex.cpp`, so the other slices' decisions stay as they were. The `src/dos/dos_mscdex.cpp GetFileName` entry is `open`; the general `GetFileName` entry is still `none:accessor`.
- Header `engine` list: E_Exit and ReadSectors added.
- Changed decisions: none. I altered `GetFileName` by mistake once and restored it.