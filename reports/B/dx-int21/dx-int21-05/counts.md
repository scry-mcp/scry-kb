# dx-int21-05

Slice of lane dx-int21: INT 21h calls 0x21/0x50 to 0x21/0x62 (28 listed keys).

## Entries

- Written: 23 new entries, plus one taken from the seed, verified and corrected in two rows
  (0x21/0x5A, from the pilot).
- Not written: none.
- Entry 0x21/0x58 replaces the listed keys 0x21/0x58/0x00, 0x21/0x58/0x01, 0x21/0x58/0x02
  and 0x21/0x58/0x03. Ralf Brown gives those four subfunctions inside two sections of the
  same AH=58h family, with one Return and one Notes for each pair, so the document gives one
  region for the family: the entry is the family, with a row for each subfunction, and the
  four keys are answered from it (the entries list is not a key list, see the mandate).
- 0x21/0x5A was in the seed and already in the dictionary in today's form; it was checked and
  two of its rows corrected under the reader's rule: the hang row now keeps the doc's condition
  (the path is the root directory), and the name row no longer claims "in every DOS version".

## Rows of the slice

- 246 rows: 172 `doc`, 74 `dosbox-x`.
- Emulator notes by class: `extra` 31, `place` 24, `differs` 16, `absent` 3.
- Closures: `agrees` 74 (one of them `nothing`), `unfollowed` 3, `key` 59, `version` 27,
  `see-also` 19, `preamble` 19, `structure` 18, `unseen` 21, `parent` 6, `build` 2.

## Callees

Decisions added to `pkg/knowledge_rows/callees.json` (none existing was changed):

- `dosbox-x:DOS_ChildPSP` = writes
- `dosbox-x:SetBlockDevices` = writes
- `dosbox-x:DOS_GetFileDate` = writes
- `dosbox-x:DOS_GetMemAllocStrategy` = none:accessor
- `dosbox-x:GetUMBChainState` = none:accessor
- `dosbox-x:gethostname` = none:libc
- `dosbox-x:GetComputerName` = none:libc
- `dosbox-x:DOS_Rename` = engine
- `dosbox-x:DOS_SetFileDate` = engine
- `dosbox-x:DOS_SetMemAllocStrategy` = engine
- `dosbox-x:DOS_LinkUMBsToMemChain` = engine
- `dosbox-x:DOS_LockFile` = engine
- `dosbox-x:Network_SetNamedPipeState` = engine
- `dosbox-x:Network_PeekNamedPipe` = engine
- `dosbox-x:Network_TranscateNamedPipe` = engine

The eight `engine` callees were also added to the dictionary's `engine` list, which the checker
requires before an `engine` decision closes a call: DOS_Rename, DOS_SetFileDate,
DOS_SetMemAllocStrategy, DOS_LinkUMBsToMemChain, DOS_LockFile, Network_SetNamedPipeState,
Network_PeekNamedPipe, Network_TranscateNamedPipe.

## Documents

The official document of the slice is Ralf Brown's interrupt list (INTERRUP.G and INTERRUP.H),
already in the document table. No document was found, captured or added; none is NEEDS-OCR.

## Dictionary header

`title` said "INT 21h, fifteen DOS file and device calls" while the file held 113 entries, and
`covers` named only the pilot's calls. Both were replaced: `title` "INT 21h, the DOS services",
`covers` "INT 21h, the DOS services: file, device and network calls."
