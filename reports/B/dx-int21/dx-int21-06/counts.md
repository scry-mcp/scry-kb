# dx-int21-06

Slice of lane dx-int21: INT 21h calls 0x21/0x63 to 0x21/0x6F (28 listed keys). No key of the
list was in the seed or already in the dictionary.

## Entries

- Written: 28, all of them. Keys: 0x21/0x63, 0x21/0x64, 0x21/0x65, 0x21/0x65/0x01,
  0x21/0x65/0x02, 0x21/0x65/0x03, 0x21/0x65/0x04, 0x21/0x65/0x05, 0x21/0x65/0x06,
  0x21/0x65/0x07, 0x21/0x65/0x20, 0x21/0x65/0x21, 0x21/0x65/0x22, 0x21/0x65/0x23,
  0x21/0x66, 0x21/0x66/0x01, 0x21/0x66/0x02, 0x21/0x67, 0x21/0x68, 0x21/0x69,
  0x21/0x69/0x00, 0x21/0x69/0x01, 0x21/0x6A, 0x21/0x6B, 0x21/0x6C, 0x21/0x6D,
  0x21/0x6E, 0x21/0x6F.
- Not written: none.
- The family keys 0x21/0x65, 0x21/0x66 and 0x21/0x69 keep their subfunction keys: the list
  documents each subfunction on its own lines, so each subentry holds its own official region
  and its own rows.
- `source: emulator`: 0x21/0x66 only, because Ralf Brown has no section for the AH=66h family
  itself, only for 6601h and 6602h. Its `searched` names the five places with what each gave.

## Rows of the slice

- 251 rows: 173 `doc`, 78 `dosbox-x`.
- Emulator notes by class: `extra` 23, `place` 19, `differs` 18, `absent` 18.
- Closures: `agrees` 44, `unfollowed` 8, `key` 78, `see-also` 22, `preamble` 28,
  `parent` 32, `structure` 26, `unseen` 14, `layout` 8, `elsewhere` 7, `build` 5,
  `version` 4.

## Callees

Added to `pkg/knowledge_rows/callees.json` (no existing decision was changed):

- `engine` (each name also added to the dictionary's `engine` list): DOS_FlushFile,
  SetNumFiles, DOS_OpenFileExtended, MSG_Init, unbuild, rebuild, DOSBox_SetMenu,
  DOSBox_NoMenu, DOSBox_SetSysMenu, ShutFontHandle, InitFontHandle, JFONT_Init, ttf_reset,
  UpdateDefaultPrinterFont, SetupDBCSTable, runRescan, SwitchLanguage.
- `none:accessor`: isSupportedCP, Get_string, DOS_GetLoadedLayout, DOS_UTF8NamesMode,
  DOS_UTF8Names_IdentityUpcase.
- `none:libc`: end, mem_strlen, tolower.
- `none:copy`: MEM_BlockRead.
- `writes`: MEM_BlockWrite.

`end` was named from the call `country_code_map.end()`: the table matches a call by its bare
last identifier, and the qualified spelling is refused by the table's own format.

## Documents

The official document of the slice is Ralf Brown's interrupt list (INTERRUP.H), already in
the document table. No document was found, captured or added; none is NEEDS-OCR. The OS/2
sections inside the 6Fh range, and the DR DOS and Novell lines elsewhere, are closed
`version` or kept as `is` rows naming the product.

## Dictionary state

`rows check --partial int21.json`: exit 0. 168 entries, 15205 items, 0 open, 0 faults.

## Audit

One read-only pass (`opt-postwork-auditor`, sonnet) over `review-int21.txt`, asked for a
sentence that says more than its lines and an `agrees` whose lines do not show its row. 13
findings. Verified against the lines and the DOSBox-X source; all 13 stood and were fixed:

- 0x21/0x65: the parent's only `out` row was closed `agrees` over a refusal that sets CF and
  stores error 1 in `dos.errorcode` but never writes AX; it is now a `differs` note over the
  whole branch.
- 0x21/0x65/0x02,03,04,05,06,07: the "DWORD pointer at offset 0x01" half was not quoted;
  each now quotes its own line of table 01750 (2445-2456).
- 0x21/0x65/0x01: two notes named sources outside their quotes; both reworded.
- 0x21/0x65/0x03: the citation now begins at the `case 0x03` label.
- 0x21/0x65/0x21 and 0x21/0x65/0x22: the copy/capitalize/write-back note now quotes 3016-3022.
- 0x21/0x65/0x23, 0x21/0x63: negations now cite the whole body that shows them.
- 0x21/0x66/0x02 and 0x21/0x6C: the success CF row was split from the handle/status row, so
  each has its own verdict, and two restatements of official lines were removed as notes.
- 0x21/0x6A: an `extra` note restating "AH=68h" was removed; the `agrees` closure holds the
  store.
- 0x21/0x6B, 0x21/0x69 and 0x21/0x69/0x00-01: sentences that described the default handler or
  the shared IOCTL path while quoting only the case label were reworded to what the quote says.
