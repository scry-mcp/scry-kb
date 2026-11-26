SLICE

dx-bios-04 of lane dx-bios, dictionaries `int16` and `int1a`, emulator dosbox-x. Dictionary files written in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-bios/pkg/knowledge_rows/`; reviews, counts and times in the slice folder.

WRITTEN

28 entries, all of the list:

- int16 (8): `ibm-pc:call:0x16/0x51`, `0x16/0x55`, `0x16/0xDB`, `0x16/0xF0`, `0x16/0xF1`, `0x16/0xF2`, `0x16/0xF5`, `0x16/0xF6`.
- int1a (20, new dictionary): `0x1A/0x00`, `0x01`, `0x02`, `0x03`, `0x04`, `0x05`, `0x80`, `0x81`, `0x82`, `0x83`, `0x84`, `0x85`, `0xB1` and its children `0xB1/0x01`, `0xB1/0x02`, `0xB1/0x03`, `0xB1/0x08`, `0xB1/0x09`, `0xB1/0x0A`, `0xB1/0x0B`.

NOT WRITTEN

None.

CHECK

- `rows check --partial int16.json` rc=0: 21 entries, 460 items, 0 open, 0 faults.
- `rows check --partial int1a.json` rc=0: 20 entries, 619 items, 0 open, 0 faults.

Both with `--partial` because neither dictionary holds every function of its interrupt. The parent `0x1A/0xB1` closes cases `0x0C` and `0x0D` as `parent` to entries this slice does not write; `--partial` counts them as owed, and they would be red without it.

DOCUMENTS

- Found and used, already in the sources: Ralf Brown's list release 61, `INTERRUP.D` (int16 AH=51h and the three AH=55h sections; INT 1Ah time, RTC and Tandy sections) and `INTERRUP.E` (PCI BIOS).
- Added to the document table: none. NEEDS-OCR: none.
- No official document exists for these, so their entries are `source: emulator` with `searched` filled from real lookups (MAME tree searched, maker sites, bitsavers/archive.org searches, list index): `0x16/0xDB` (ETen), `0x16/0xF0`, `F1`, `F2`, `F5`, `F6` (J-3100; RBIL 61 has no J-3100 INT 16 section, only the INT 17 AH=F5h namesake), and the `0x1A/0xB1` dispatch (the list has a section per AX=B1xx function, none for the dispatch).

OLD ENTRY WRONG

- `0x1A/0x81`: the old entry was emulator-only. The list documents it at `INTERRUP.D` 6393-6400 as `AX=8100h`; written official.
- `0x16/0x55`: the old entry was emulator-only and described one log line. The list documents `AX=5500h`, `AX=55FEh`, `AX=55FFh`; written official with all three sections.
- `0x16/0x51`: no contradiction; the old `differs` (AH=02h from the emulator against 01h in the list) is kept as a `differs` note on the row that gives 01h.

QUESTIONS

1. `nothing` cannot close a row that says nothing is returned when the body calls an `engine` callee. `0x1A/0x03` row 2 and `0x1A/0x05` row 2 cite whole case bodies that store no register but call `InitRtc`/`RtcUpdateDone` (engine), so the checker rejects `nothing` ("calls InitRtc ... whose effect the callee table does not read"). I closed them with a plain `agrees` over the body, which needs an effect and accepts the CMOS writes. Recommendation for whoever fixes the rule: an `engine` call should be allowed inside a `nothing` body, since "the engine may do something" does not mean a register is returned.
2. `REQUIRED["call"]` forces an `out` row on a call that returns nothing, which makes the writer invent a subject (`out AH` on `0x1A/0x01` and `0x1A/0x03`, where the document only says "Return: nothing"). `out none` exists in other dictionaries (int10) and is what I would expect the requirement to accept as it stands; here I used `out AH` with a sentence that says AH is left as the caller passed it, which the emulator shows, but the document does not name AH.

CALLEES

Added, none changed:

`dosbox-x:J3_GetMachineCode` engine; `InitRtc` engine; `RtcUpdateDone` engine; `ReadCmosByte` none:accessor; `WriteCmosByte` writes; `TandyDAC_Handler` open; `Tandy_TransferInProgress` none:accessor; `Tandy_SetupTransfer` engine; `IO_WriteD` engine; `IO_ReadD` none:accessor; `IO_ReadW` none:accessor; `IO_WriteW` writes; `PCI_IsInitialized` none:accessor; `PCI_GetPModeInterface` none:accessor.

Header `engine` lists extended: int16 `J3_IsJapanese`, `J3_GetMachineCode`; int1a `IO_Write`, `IO_Read`, `IO_ReadB`, `CALLBACK_Idle`, `InitRtc`, `RtcUpdateDone`, `Tandy_SetupTransfer`, `IO_WriteD`. int16's `covers` names the calls this slice adds.

Audit: one `opt-postwork-auditor` pass (sonnet) over `rows review` of the 28 entries; four findings, each verified by reading and fixed (reversed CX/DX pair and a wrong scan bound on `0x1A/0xB1/0x02` row 12; `AX=8100h` misquoted as `AH=81h` on `0x1A/0x82` row 5; an overstated PC DOS claim on `0x1A/0x04` row 8).