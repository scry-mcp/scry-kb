# Slice dx-int21-07, writer

Dictionary: `int21` (`/Users/marcos/.local/state/scry/kb-groups/lanes/dx-int21/pkg/knowledge_rows/int21.json`).
Emulator with code: dosbox-x. Official source: Ralf Brown's list (`rbil61:INTERRUP.H`).

## Entries

Written: 26 of 26.
- `ibm-pc:call:0x21/0x71` long file name fns
- `0x21/0x71/0x39` lfn mkdir, `/0x3A` lfn rmdir, `/0x3B` lfn chdir, `/0x41` lfn delete,
  `/0x43` lfn attributes, `/0x47` lfn get cwd, `/0x4E` lfn find first, `/0x4F` lfn find next,
  `/0x56` lfn rename, `/0x60` lfn truename, `/0x6C` lfn create or open, `/0xA0` lfn volume info,
  `/0xA1` lfn find close, `/0xA6` lfn file info by handle, `/0xA7` lfn time convert,
  `/0xA8` lfn short name, `/0xA9` lfn server create, `/0xAA` lfn subst
- `0x21/0x73` fat32 and drive calls, `/0x00` drive flags, `/0x02` fat32 get extended dpb,
  `/0x03` fat32 get free space, `/0x05` fat32 abs disk rw
- `0x21/0xE0` unhandled e0h, `0x21/0xEF` ancient art cga (both `source: emulator`)

Not written: none.

No listed key was folded into a ranged key; every key of the list is its own entry.
`0x21/0x71/0xA7` and `/0x60` and `/0xAA` each cover several subfunction sections of the list
(BL=00/01, CL=00/01/02, BH=00/01/02) as one entry, because the emulator answers them in one
routine and the list gives one section per selector.

## Rows

259 rows: 182 `doc`, 77 `dosbox-x`.

Notes by class: 36 `extra`, 40 `differs`, 1 `absent`.

Verdict closures: 107 `agrees`, 25 `unfollowed`.

Other closures: 70 `key`, 28 `see-also`, 20 `parent`, 15 `structure`, 11 `preamble`,
11 `build`, 3 `layout`, 5 `version`, 54 `unseen`.

## Callees

Added to `callees.json` (none changed):
- `open`/`shared`: the 17 `DOS_Int21_71xx` bodies, each `shared:ibm-pc:call:0x21/0x71/<sub>`
  because the subfunction entry holds the body and the parent case calls it.
- `writes`: `DOS_LFN_NameWrite`, `DOS_LFN_FindData`, `set_dword`, `StoreCommandTail`,
  `RestoreCommandTail`, `SetFileHandle`, `GetFindData`.
- `engine`: `DOS_GetCompressedFileSize`, `DOS_CreateOpenFile`, `DOS_CloseFindSnapshot`,
  `runMount`, `Flush`, `Seek`, `DOS_25Handler_Actual`, `DOS_26Handler_Actual`.
- `none:copy`: `DOS_LFN_StrCopy`.
- `none:accessor`: `DOS_LFN_InputOK`, `DOS_GetFileAttrEx`, `dynamic_cast`,
  `FindFreeFileEntry`, `FindEntryByHandle`, `RemoveRef`, `GetDrive`, `IsOpen`, `GetSerial`,
  `GetInfo`, `GetSeekPos`, `GetBPB`, `is_fat32`, `GetFirstClusterOffset`,
  `GetHighestClusterNumber`, `isRemovable`.
- `none:libc`: `time`, `localtime`, `mktime`, `CloseHandle`, `SetFileTime`, `strlen`,
  `strcmp`, `strcpy`, `strcat`, `strrchr`, `toupper`, `memset`.

The dictionary header's `engine` list gained the six names those `engine` decisions need:
`DOS_GetCompressedFileSize`, `DOS_CreateOpenFile`, `DOS_CloseFindSnapshot`, `runMount`,
`DOS_25Handler_Actual`, `DOS_26Handler_Actual`.

## Documents

Found: none new. The list (`rbil61:INTERRUP.H`) is the official document of a DOS call and already
in the table; every `doc` row quotes it.
Missing: none.
NEEDS-OCR: none.
`source: emulator` entries: `0x21/0xE0` and `0x21/0xEF`, with `searched` filled; the list has
sections for AH=E0h and AH=EFh only under other products (DOS Plus, OS/286, DoubleDOS, NetWare,
a virus), none for DOS.
