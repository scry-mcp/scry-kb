SLICE
dx-int21-06: INT 21h calls 0x21/0x63 to 0x21/0x6F of lane dx-int21, dictionary `int21` under `pkg/knowledge_rows/`, official source Ralf Brown's list (INTERRUP.H).

WRITTEN
28 entries, all the listed keys: 0x21/0x63, 0x21/0x64, 0x21/0x65, 0x21/0x65/0x01, 0x21/0x65/0x02, 0x21/0x65/0x03, 0x21/0x65/0x04, 0x21/0x65/0x05, 0x21/0x65/0x06, 0x21/0x65/0x07, 0x21/0x65/0x20, 0x21/0x65/0x21, 0x21/0x65/0x22, 0x21/0x65/0x23, 0x21/0x66, 0x21/0x66/0x01, 0x21/0x66/0x02, 0x21/0x67, 0x21/0x68, 0x21/0x69, 0x21/0x69/0x00, 0x21/0x69/0x01, 0x21/0x6A, 0x21/0x6B, 0x21/0x6C, 0x21/0x6D, 0x21/0x6E, 0x21/0x6F. None was in the seed or already in the dictionary. 251 rows: 173 `doc`, 78 `dosbox-x`; notes `extra` 23, `place` 19, `differs` 18, `absent` 18. One read-only audit (`opt-postwork-auditor`, sonnet) returned 13 findings; all 13 were verified against the lines and the source and fixed.

NOT WRITTEN
None.

CHECK
`rows check --partial int21.json`: exit 0 (168 entries, 15205 items, 0 open, 0 faults).

DOCUMENTS
Found: Ralf Brown's interrupt list, already in the table; no document was added and none is NEEDS-OCR. `source: emulator` is one entry, 0x21/0x66, because the list has no section for the AH=66h family, only for 6601h and 6602h; its `searched` names the five places.

OLD ENTRY WRONG
0x21/0x65/0x03: the old description says "Returns a pointer to the lowercase table", but the lines and the code both give the DBCS lead-byte table (the old entry's own `behaviour` already said so). Corrected in the new entry as a `differs` note. No other contradiction: every other old entry agrees with the lines and says less.

QUESTIONS
None on a rule of the check. Two limitations met, not blockers: the callee table takes a bare last identifier, so `country_code_map.end()` forced a decision on `end`, which now applies to any `.end` call; and the `on` grammar needs `out <word>`, so a "returns nothing" row is spelled `out none`.

CALLEES
Added, never changing an existing decision. `engine` (each also added to the dictionary's `engine` list): DOS_FlushFile, SetNumFiles, DOS_OpenFileExtended, MSG_Init, unbuild, rebuild, DOSBox_SetMenu, DOSBox_NoMenu, DOSBox_SetSysMenu, ShutFontHandle, InitFontHandle, JFONT_Init, ttf_reset, UpdateDefaultPrinterFont, SetupDBCSTable, runRescan, SwitchLanguage. `none:accessor`: isSupportedCP, Get_string, DOS_GetLoadedLayout, DOS_UTF8NamesMode, DOS_UTF8Names_IdentityUpcase. `none:libc`: end, mem_strlen, tolower. `none:copy`: MEM_BlockRead. `writes`: MEM_BlockWrite.