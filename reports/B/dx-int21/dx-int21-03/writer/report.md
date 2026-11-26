SLICE: dx-int21-03, dictionary `int21`, calls 0x21/0x33 to 0x21/0x42. Merged into the shared dictionary.

WRITTEN: 28 of 28.
- 0x21/0x33, with variants 0x00 to 0x07.
- 0x21/0x34, 0x21/0x35, 0x21/0x36.
- 0x21/0x37, with variants 0x00 to 0x03.
- 0x21/0x38, 0x21/0x39, 0x21/0x3A, 0x21/0x3B.
- 0x21/0x3C to 0x21/0x42. These seven came from the pilot's seed and are brought to today's rules.

NOT WRITTEN: none.

CHECK: `rows check --partial` on the shared `int21.json` exits 0 (84 entries, 0 faults, 0 open). Run without `--partial`, it exits 1. The only unresolved owners come from my entries and other slices' entries: `ibm-pc:call:0x21` (the INT 21h handler entry, which no slice lists) and the entries of slices 04 to 07.

Audit: one read-only pass (`opt-postwork-auditor`, sonnet) over all 28 entries gave 15 findings. I checked each against the source; all stood and are fixed in the merged dictionary. They were:
- Sentences saying more than their lines: the 64 KB cut of read and write (it is also capped at CX), the unlink and retry rows of 0x41, the wildcard delete of 0x41, the Japanese-display device names of 0x3D, the sharing bits of 0x3D, "a DOS 2 call" where the line says "DOS 2+", and "with the error DOS_MakeName set".
- Verdicts whose lines did not show the row: 0x42 row 5 (the signed offset), 0x34 row 2 (the byte is the InDOS flag), 0x3E row 15.
- Quotes that did not carry the whole claim: 0x3D row 14 and 0x38 row 20.

DOCUMENTS: Ralf Brown's list only. Nothing found, nothing added, no NEEDS-OCR.

OLD ENTRY WRONG: the pilot seed was close to correct. What I fixed in it, by quoted lines:
- 0x3E row 8 (AH preserved) cannot be proven over a 49-line case, so it is now an `is` row.
- 0x3F row 11 and row 20, and 0x40 rows 15 and 19, said more than their lines.
- 0x3D, 0x41 and 0x3E sentences, per the audit above.

QUESTIONS:
- **`unseen` for state items:** the `state dos.errorcode` item (stores at dos.cpp:397, 3073, 5669) and `countryNo` (2942) have no owning entry, so I closed them `unseen` (31 closures). The rule describes `unseen` as for a debugger's own listing. If the owner should be `ibm-pc:call:0x21` instead, the 0x21 entry has to exist.
- **0x33/0x01 and the `out` row:** its only Return line is Novell DOS 7's. The check requires an `out` row, and the version rule says another product's line is closed `version`. I wrote a doc row naming Novell DOS 7, with an `absent` verdict.
- **`on: is` rows:** I used them for doc statements about DOS internals no call can do, such as InDOS being incremented and decremented, and the critical-error-flag layout. The emulator-side gap (nothing in the lines maintains InDOS) is therefore not stated as a note.

CALLEES: add-only; no existing decision changed.
- 15 keys added to `callees.json`: `DOS_GetFreeDiskSpace`, `DOS_CommonFAT32FAT16DiskSpaceConv`, `DOS_MakeDir`, `DOS_RemoveDir`, `DOS_ChangeDir` (these five `shared:` to my own entries), `AllocationInfo32`, `MakeDir`, `RemoveDir`, `Network_MakeDir`, `Network_RemoveDir`, `DOS_GetCurrentDir`, `DOS_SetCountry` (all `engine`), `MIN` (`none:macro`), `strcasecmp` (`none:libc`), and `src/dos/dos.cpp MEM_BlockWrite` as `writes`.
- 7 names added to the header `engine` list: `AllocationInfo32`, `DOS_GetCurrentDir`, `DOS_SetCountry`, `MakeDir`, `Network_MakeDir`, `Network_RemoveDir`, `RemoveDir`.
- The `MEM_BlockWrite` `writes` line is the one that affects others. The generic `none:copy` stays, and the earlier slices' entries still pass with it. Slices 04 to 07 will now owe a verdict on each `MEM_BlockWrite` call in dos.cpp. I added it because without it the "buffer at DS:DX filled" row of 0x38 could not be proven (a `none:copy` call is not an effect).

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-int21/dx-int21-03`: `review-int21.txt`, `counts.md`, `times.tsv`, `callees-added.json` and `engine-added.json`.