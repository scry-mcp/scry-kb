The slice is closed. Final report:

---

**SLICE**
dx-int21-07, lane dx-int21 (dictionary `int21`, emulator dosbox-x, official source Ralf Brown's list).

**WRITTEN** (26 of 26)
`0x21/0x71` (parent), `0x71/0x39` mkdir, `0x3A` rmdir, `0x3B` chdir, `0x41` delete, `0x43` attributes, `0x47` get cwd, `0x4E` find first, `0x4F` find next, `0x56` rename, `0x60` truename, `0x6C` create or open, `0xA0` volume info, `0xA1` find close, `0xA6` file info by handle, `0xA7` time convert, `0xA8` short name, `0xA9` server create, `0xAA` subst; `0x21/0x73` (parent), `0x73/0x00` drive flags, `0x73/0x02` extended DPB, `0x73/0x03` free space, `0x73/0x05` absolute disk rw; `0x21/0xE0` and `0x21/0xEF`, both `source: emulator` with `searched` filled. 259 rows (182 doc, 77 emulator); 36 `extra`, 40 `differs`, 1 `absent`; 107 `agrees` and 25 `unfollowed` verdicts. One read-only audit (opt-postwork-auditor, sonnet) over `rows review`: 17 findings, 15 verified and fixed (six `agrees` turned into the `differs` their code shows, one row that misread the list's notes on AH=71AAh, one BL=2 build gap, table material added to six doc rows, weak citations extended); finding 12 kept (the tool lists `input reg_dl` on the cited line, which is what an `in DL` row's verdict shows); finding 17 is the question below.

**NOT WRITTEN**
None.

**CHECK**
`rows check --partial int21` → exit 0 (whole dictionary: 194 entries, 17208 items, open 0, faults 0; my 26: 2003 items, open 0, faults 0). Without `--partial` → exit 1, the only faults being the nine lines closed for `ibm-pc:call:0x21`, an entry no slice has written yet.

**DOCUMENTS**
None found or added; the list is the official document of a DOS call and already in the table. No NEEDS-OCR. The two `source: emulator` entries say so in `searched`: the list has AH=E0h/EFh sections only under DOS Plus, OS/286, DoubleDOS, NetWare and a virus, never for DOS.

**OLD ENTRY WRONG**
- Old `0x21/0x71` said the AX=0002h UTF-8 refusal applied only to AL=39h, 3Ah, 3Bh, 41h, 43h, 4Eh, 56h, 60h, 6Ch and A8h. The lines show the refusal gate at `dos.cpp:3209-3213` runs for every AL under AH=71h, A0/A1/A6/A7/A9/AA included.
- Old `0x21/0x73/0x00` said "any other CL" returns AX=FFFFh; CL is consulted only in the AL=0 branch, and AL=1-3,5 never read it.

**QUESTIONS**
The verdict rule cannot cite the AH=71h preamble from a subfunction entry: the `agrees` on each subfunction's CF=1 row shows CF and the DOS error, but the list's "7100h if function not supported" comes from `dos.cpp:3203-3206`, which lies in the parent's region. A closure there is refused as "closes no listed item", so the 0x7100 clause is shown only in the parent entry. Blocked rows: the CF=1 row of `0x71/0x39, 3A, 3B, 41, 43, 47, 4E, 4F, 56, 6C, A0, A1, A6, A8, AA`.

**CALLEES**
Added (none changed): the 17 `DOS_Int21_71xx` as `shared:ibm-pc:call:0x21/0x71/<sub>`; `writes`: `DOS_LFN_NameWrite`, `DOS_LFN_FindData`, `set_dword`, `StoreCommandTail`, `RestoreCommandTail`, `SetFileHandle`, `GetFindData`; `engine`: `DOS_GetCompressedFileSize`, `DOS_CreateOpenFile`, `DOS_CloseFindSnapshot`, `runMount`, `Flush`, `Seek`, `DOS_25Handler_Actual`, `DOS_26Handler_Actual`; `none:copy`: `DOS_LFN_StrCopy`; `none:accessor`: 16 names; `none:libc`: 12 names. The header's `engine` list gained the six names those `engine` decisions need.

Files in the slice folder: `review-int21.txt`, `check-int21.txt`, `check-strict.txt`, `counts.md`, `times.tsv` (1795464429 → 1795466143).