# dx-svc2-05 counts (dictionaries int67 and xms)

## Entries
- int67: 12 of 12 written, ids `ibm-pc:call:0x67/0xDE` and `0x67/0xDE/0x00` through `0x67/0xDE/0x0C` (0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07, 0x0A, 0x0B, 0x0C).
- xms: 22 of 22 written, ids `ibm-pc:call:0x43/0x00` through `0x43/0x11`, plus `0x88`, `0x89`, `0x8E`, `0x8F`.
- Not written: none.

The 0x67/0xDE group entry is `source: emulator`: no official document speaks of the
group, only of each subfunction; its five places searched are in the entry.

## Rows
- 235 rows: doc 162, dosbox-x 73.
- dosbox-x notes by `vs`: place 34, extra 30, differs 8, absent 1.
- doc rows by subject: is 54, out 83, in 22, when 2, does 1.

## Verdict closures
agrees 109, unfollowed 12, plus the notes differs 8 and absent 1. Other closures:
key 55, see-also 33, version 9, structure 19, parent 12, layout 1.

## Callees added (dosbox-x), none changed
- `writes`: SET_RESULT.
- `none:accessor`: phys_readd, CALLBACK_GetBase, GetStartOfUMBChain, GetUMBChainState.
- `engine`: XMS_QueryFreeMemory, XMS_AllocateMemory, XMS_FreeMemory, XMS_MoveMemory,
  XMS_LockMemory, XMS_UnlockMemory, XMS_GetHandleInformation, XMS_ResizeMemory,
  XMS_LocalEnableA20, XMS_LocalDisableA20, DOS_LinkUMBsToMemChain,
  DOS_GetMemAllocStrategy, DOS_SetMemAllocStrategy, DOS_AllocateMemory, DOS_FreeMemory,
  CPU_SetCPL, CPU_TSS_ForceBusy, CPU_LLDT, CPU_LTR.
- The engine names were added to the `engine` list of the int67 and xms headers
  (CPU_SET_CRX, CPU_LGDT, CPU_LIDT, CPU_JMP were already `engine` in the table and joined
  the int67 header's list).
- `DOS_IS_IN_HMA` keeps its existing `shared:ibm-pc:call:0x21` decision.

## Documents
- Ralf Brown's list only (INTERRUP.P for INT 67h, INTERRUP.L for the XMS driver).
- Found or added: none. NEEDS-OCR: none.

## Audit
One read-only auditor (sonnet) over both review files, seven findings. Verified by reading:
- 0x67/0xDE/0x0C row 10: offsets 04h/08h are linear addresses of the GDTR and IDTR values,
  not the values; the row said otherwise. Fixed.
- 0x43/0x0E row 6: the `agrees` cited the mask at 618 alone; now 617-618 together. Fixed.
- 0x67/0xDE/0x01 row 3: the `agrees` cited one descriptor dword; now 1246-1254. Fixed.
- 0x67/0xDE/0x0B row 6: the source imposes a duty to restore; the row stated it as a fact.
  Fixed to "must restore".
- Two findings (0x43/0x01 row 2, `in DX`; 0x67/0xDE/0x00 row 2, the "run-time code" clause)
  described rows already rewritten before the auditor read them; checked in the current review
  and left as they stand.

## Checks
- `rows check --partial int67.json`: seen in check-int67.txt, exit 0.
- `rows check --partial xms.json`: seen in check-xms.txt, exit 0. Without `--partial` it
  fails on the two `DOS_IS_IN_HMA` calls, whose owner `ibm-pc:call:0x21` lives in another
  lane's dictionary and is not in this folder.
