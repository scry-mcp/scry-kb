**SLICE**
dx-svc2-03, lane dx-svc2, dictionaries int67 and int33, emulator dosbox-x.

**WRITTEN**
28 of 28, all in the slice folder's `counts.md`.
- int67 (new file, 27 entries): `0x67/0x40`, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47, 0x48, 0x4B, 0x4C, 0x4D, `0x4E`, `0x4E/0x00`, `0x4E/0x01`, `0x4E/0x02`, `0x4E/0x03`, 0x4F, `0x50`, `0x50/0x00`, `0x50/0x01`, 0x51, 0x52, 0x53, 0x54, 0x57, 0x58.
- int33 (added to the file of slices 01 and 02): `0x33/0x53/0xC1`.
- 315 rows: 230 doc, 85 dosbox-x notes (place 28, differs 25, extra 16, absent 16).

**NOT WRITTEN**
None.

**CHECK**
`rows check --partial` on the final files, run after the audit fixes:
- int67: exit 0, 27 entries, 798 items, open 0, faults 0 (`check-int67.txt`).
- int33: exit 0, 57 entries, 1258 items, open 0, faults 0 (`check-int33.txt`).

**DOCUMENTS**
- INT 67h: Ralf Brown's list (`INTERRUP.P`).
- `0x33/0x53/0xC1` is not in Ralf Brown's list. I found the maker's document, the Logitech CyberMan 3D SWIFT supplement 1.0, which describes function 53C1h.
  - I kept the PDF and an OCR-text capture (`pdftotext -raw`) as `CyberMan3D-SWIFT.*` in `~/.local/state/scry/documents/`.
  - Its row is in the new `pkg/knowledge_index/datasheets.json`: class maker-guide, text `ocr`, the bitsavers URL and the mirrorservice copy as the archive.
  - int33's header now has `documents` and `official` (capture lines 670-715), so int33 grew a header field. The check on the other 56 entries is unchanged.
  - The capture's glyphs are doubtful in places (`53Clh`, `l` for 1, the byte table). The rows say so.
- NEEDS-OCR: none.

**OLD ENTRY WRONG**
- `0x67/0x4C`: old dictionary not used.
- DOSBox-X departs from the document in these places:
  - `0x42`: DX is the largest free block divided by 4, not a total.
  - `0x4F` and `0x4E/0x01`: an unsupported subfunction returns 84h where the document says 8Fh.
  - `0x51`: BX keeps the requested count; the document says it returns the actual count.
  - `0x52`: the set-attribute subfunction stores nothing and falls through into the AL=02h code.
  - `0x58`: any AL gets status 00h; none gets 8Fh.
- Cyberman: the 53C1h case only logs and writes no AX or buffer.

**QUESTIONS**
- A status stored through a macro cannot be shown by an `agrees`.
  - Example: `reg_ah=EMM_NO_ERROR` is 00h only through the `#define` at line 107, and `agrees` refuses that line. `absent` refuses it too.
  - It blocks the "status can be 00h" rows in 0x40 to 0x4B and the like. Those rows are closed on the store alone.
- An `absent` over a body of 13 or more lines is impossible (`0x58` case 13 lines, `EMM_MapPage` 46). I used `differs` with the returns quoted instead.
- `0x57` row 4: no `agrees` line can show the `reg_al==1` test, because a line holding only a condition faults.
- The status-value tables of Ralf Brown's list (#03648, #03650, #03652) are in no entry's region, so no row states what a status code means. I left them out because the document lists them once for every call; a separate dictionary of EMS errors would own them.
- `rows quote` reads the pin, not the working tree of `dosbox-x-presence`. The worktree's `mouse.cpp` is 25 lines off the pin. I caught it when `cover` showed different lines and re-read everything through the tool.

**CALLEES**
No existing decision was changed. Added for dosbox-x:
- File-scoped to `src/ints/ems.cpp` (so int33's decisions are untouched):
  - `mem_writew`, `mem_writeb` and `MEM_BlockWrite` as `writes`.
  - `MEM_BlockRead` as `engine`.
- `engine` (also in the int67 header): 15 names, from `MEM_FreeTotal` to `EMS_ZeroAllocation`.
- `none`: `mem_readw` and `mem_readd` as `none:accessor`, `memset` as `none:libc`.
- `open`, each held by the entry that owns its body: 16 `EMM_*`, `ValidHandle` and handle helpers. The full list is in `counts.md`.

The audit found 14 problems and all 14 were real. 13 are fixed and one is the `0x57` row 4 limit above.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-svc2/dx-svc2-03`:
- `review-int67.txt`
- `review-int33.txt` (my Cyberman entry only)
- `check-int67.txt`
- `check-int33.txt`
- `counts.md`
- `times.tsv`