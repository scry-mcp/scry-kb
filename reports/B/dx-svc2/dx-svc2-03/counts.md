# dx-svc2-03 counts (dictionaries int67 and int33)

Entries written: 28 of 28. int67: 0x67/0x40 to 0x48, 0x4B, 0x4C, 0x4D, 0x4E and its four subfunctions, 0x4F, 0x50 and its two subfunctions, 0x51 to 0x54, 0x57, 0x58 (27 entries, new file). int33: 0x33/0x53/0xC1 (added to the file of slices 01 and 02). Not written: none.

Rows: 315 (doc 230, dosbox-x 85).
- dosbox-x notes by vs: place 28, differs 25, extra 16, absent 16.
- Closures: agrees 197 (one with `nothing`), unfollowed 6, key 22, see-also 15, structure 15, layout 9, parent 9, version 2, elsewhere 1.

Callees added (dosbox-x), none changed:
- file-scoped to src/ints/ems.cpp: mem_writew, mem_writeb, MEM_BlockWrite = writes; MEM_BlockRead = engine.
- engine: MEM_FreeTotal, MEM_FreeLargest, MEM_TotalPages, MEM_AllocatePages, MEM_ReleasePages, MEM_ReAllocatePages, MEM_NextHandle, MEM_NextHandleAt, MEM_AllocatePages_A20_friendly, PAGING_MapPage, PAGING_GuestPageTablesChanged, XMS_GetEnabledA20, XMS_EnableA20, EMM_SetPTE, EMS_ZeroAllocation.
- none: mem_readw, mem_readd = none:accessor; memset = none:libc.
- open (each holds its body as a region in the entry named): EMM_GetTotalPages and EMM_GetFreePages (0x42), EMM_AllocateMemory (0x43), EMM_MapPage (0x44), EMM_ReleaseMemory (0x45), EMM_SavePageMap (0x47), EMM_RestorePageMap (0x48), ValidHandle (0x4C), EMM_GetPagesForAllHandles (0x4D), EMM_RestoreMappingTable (0x4E/0x01), EMM_PartialPageMapping (0x4F), EMM_MapSegment (0x50/0x01), EMM_ReallocatePages (0x51), GetSetHandleAttributes (0x52), GetSetHandleName (0x53), HandleNameSearch (0x54), MemoryRegion and LoadMoveRegion (0x57).

Documents: INT 67h from Ralf Brown's list (INTERRUP.P). INT 33h AX=53C1h is not in Ralf Brown's list; found and added: Logitech CyberMan 3D SWIFT supplement 1.0 (maker-guide, OCR text layer, pdftotext -raw), as CyberMan3D-SWIFT.raw.txt in ~/.local/state/scry/documents, with its row in pkg/knowledge_index/datasheets.json; int33's header gained `documents` and `official` (capture lines 670-715) for it. No NEEDS-OCR.

Audit: one read-only auditor (sonnet), 14 findings. All 14 stood and were fixed except one that is a tool limit (0x57 row 4: no cited line can show the `reg_al==1` test, because a line holding only a condition faults in an agrees). Fixes: 0x4C row 8 reworded and its quoted lines widened; 0x42 BX cites the whole callee body; 0x43 DX and 0x4D BX add the call line that hands the register; 0x4E/0x02 rows 5, 8, 10 (unfollowed for the callee's status, 1063-1064 for the read, line 703 quoted in the note); 0x50/0x00 and 0x50/0x01 row 5 lose the FFFFh half (0x50/0x00 gets its own row 11, unfollowed); 0x50/0x00 row 10 reworded; 0x58 row 15 cites 1123-1133; 0x57 row 19 drops "through a buffer"; Cyberman row 20 no longer claims AX keeps 0x53C1.
