# dx-svc1-02 counts

Dictionary: int2f (kind call, scope ibm-pc, source official, document Ralf Brown's list), emulator dosbox-x.

Entries written: 28 of 28 (all ids of entries.tsv). Entries not written: none.

Rows by party: doc 158, dosbox-x 93.
Notes of dosbox-x by vs: place 28, absent 34, differs 17, extra 14.
Closures: agrees 64 (5 marked nothing), unfollowed 15, structure 93, key 56, see-also 22, version 16, parent 2.

Callees added (table): DOS_HMA_LIMIT, DOS_HMA_FREE_START, DOS_HMA_CLAIMED (open); DOS_HMA_GET_FREE_SPACE (none:log); GetNumDrives, GetFirstDrive, PhysMake, mem_readb, GetTempBuffer, GetSubUnit, GetFileSystemBase (none:accessor); MSCDEX_LOG (none:log); GetDriverInfo, ReadVTOC, IsValidDrive, GetDrives, GetVersion (open); `src/dos/dos_mscdex.cpp GetFileName` (open); `src/dos/dos_mscdex.cpp mem_writeb` (writes); MEM_BlockCopy (writes); ReadSectors (engine). Header `engine` list: E_Exit, ReadSectors added. Decisions changed: none (GetFileName was altered once by mistake and restored to none:accessor; the open decision is file-specific).

Documents: Ralf Brown's list only (INTERRUP.K, INTERRUP.L, INTERRUP.M); nothing added to the document table, nothing NEEDS-OCR.
