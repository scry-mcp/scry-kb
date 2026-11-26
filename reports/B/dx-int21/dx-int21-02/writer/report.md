SLICE
dx-int21-02 (lane dx-int21, dictionary `int21`, emulator dosbox-x).

WRITTEN
28 of 28: 0x21/0x15, 0x18, 0x19, 0x1A, 0x1B, 0x1C, 0x1D, 0x1E, 0x1F, 0x20, 0x21, 0x22, 0x23, 0x24, 0x25, 0x26, 0x27, 0x28, 0x29, 0x2A, 0x2B, 0x2C, 0x2D, 0x2E, 0x2F, 0x30, 0x31, 0x32. None of them was in `seed/`, so all were written from the quoted lines.

NOT WRITTEN
None.

CHECK
- `rows check --partial` on `int21.json` (all 56 entries, slice 01's included): exit 0, `TOTAL entries 56, items 4767, open 0, faults 0`.
- Without `--partial` it will stay red until later slices write the entries my closures name as owners:
  - `ibm-pc:call:0x21`, the owner of the preamble lines in every entry.
  - `ibm-pc:call:0x21/0x4A`, which should hold the `DOS_ResizeMemory` body that 0x31 depends on.

DOCUMENTS
- Found: Ralf Brown's list, already present. Nothing was added to the document table.
- NEEDS-OCR: none.

OLD ENTRY WRONG
Nothing contradicts the old dictionary. I did not read the old entries, so I cannot say they agree either.

QUESTIONS
Four places where the check blocks a row that says something true:
1. **A call with no return, such as set DTA (0x1A), set vector (0x25), verify flag (0x2E) or 0x24.** The check requires an `out` row, so I wrote `out none`.
   - Its verdict can only be `agrees` with `nothing`, which fails when the body stores anything (0x25 and 0x2E store the vector or the flag).
   - `unfollowed` is refused when the callee is followed. I worked around it with `engine`, or with `out AL` in 0x2E. In 0x24 the `out none` row closes `unfollowed` on 2684, a `fcb.SetRandom` call the table leaves to the engine. The row is honest but says nothing about the output.
2. **`in CH/CL/DH/DL` where the register only feeds a local expression (0x2D).** A local is not a listed item, so an `agrees` on it closes nothing, and the row cannot show where the hundredths go. I cited the BCD store or closed `unfollowed` on the `CALLBACK_RunRealInt` call.
3. **A line that blanks a field with `strcpy` (0x29, bits 1 to 3).** `strcpy` is `none:libc`, so the line holds no effect. I merged the three bits into one row and cited all of lines 2086-2088.
4. **A pointer-to-register argument (`&reg_dx`, 0x31).** The check does not count it as an input, so row `in DX` closes `unfollowed` instead of `agrees`.

CALLEES
51 lines added to `callees.json`, none of the 205 existing ones changed.
- shared, owner entry given: `DOS_FCBWrite` (0x15), `DOS_GetAllocationInfo` (0x1B), `DOS_FCBRandomRead` (0x21), `DOS_FCBRandomWrite` (0x22), `DOS_FCBGetFileSize` (0x23), `DOS_FCBSetRandomRecord` (0x24), `DOS_NewPSP` (0x26), `FCB_Parsename` (0x29), `DOS_AddDays` (0x2C), `DOS_ResizeMemory` (0x4A, not yet written).
- engine, also added to the header `engine` list (14 names): `GetSizeDateTime`, `SetSizeDateTime`, `AllocationInfo`, `DOS_GetFreeDiskSpace32`, `GetRandom`, `SetRandom`, `DOS_FCBIncreaseSize`, `RealSetVec`, `MakeNew`, `CopyFileTable`, `SetCommandTail`, `SaveVectors`, `ClearBlockRecsize`, `CALLBACK_RunRealInt`.
- writes: `src/dos/dos.cpp mem_writew`.
- none:accessor: `DOS_PackDate`, `DOS_PackTime`, `mem_readd`, `RealMakeSeg`, `real_readd`, `real_writed`, `GetSize`, `RealGetVec`, `DOS_PSP`, `psp_parent`, `isvalid`, `PhysMake`, `shiftjis_lead_byte`, `isDBCSCP`, `reinterpret_cast`, `CPU_Push16`, `BCD2BIN`, `BIN2BCD`, `GetMonthDays`, `GetPSPSeg`, `SetPSPSeg`.
- none:libc: `ascii_toupper`, `strcspn`, `isalpha`, `DOS_ToUpper`.
- none:macro: `GCC_ATTRIBUTE`.

Choices to be aware of:
- `RealSetVec` is `engine`, not `writes`. It writes the vector, but with `writes` the `out none` row of 0x25 could not close.
- `DOS_GetFreeDiskSpace32` is `engine` so my entries do not depend on 0x36, which slice 03 writes.

Verdicts that are weaker than they look: 54 non-`is` doc rows closed `unfollowed`, honest but "not established". The block read and write calls 0x27 and 0x28 close that way, as do the FCB random ones. For 0x27 and 0x28 the behaviour lives in the bodies that 0x21 and 0x22 hold.

One audit ran (sonnet, read-only) over `rows review` of the 28 entries and returned 21 findings, all fixed. Each fix was a sentence narrowed, a two-halved row split, a verdict changed, or an extra cited line. Re-running `check --partial` after the fixes gave exit 0.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-int21/dx-int21-02`: `review-int21.txt`, `counts.md`, `times.tsv`, `check-int21.txt`. The builder scripts `b.py`, `calle.py`, `e/` and `audit/` are working files.