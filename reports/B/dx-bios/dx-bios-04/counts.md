# Slice dx-bios-04: what was written

## Entries

Written: 28 of 28.

- int16: 8 entries, `0x16/0x51`, `0x16/0x55`, `0x16/0xDB`, `0x16/0xF0`, `0x16/0xF1`,
  `0x16/0xF2`, `0x16/0xF5`, `0x16/0xF6`.
- int1a: 20 entries, `0x1A/0x00` to `0x1A/0x05`, `0x1A/0x80` to `0x1A/0x85`, `0x1A/0xB1`
  and its seven children `0x01`, `0x02`, `0x03`, `0x08`, `0x09`, `0x0A`, `0x0B`.

Not written: none.

## Rows by party

| dictionary | doc rows | dosbox-x notes |
|---|---|---|
| int16 | 15 | 27 |
| int1a | 122 | 92 |

## Verdicts and notes by class

| dictionary | agrees | unfollowed | differs | absent | extra | place | other closures |
|---|---|---|---|---|---|---|---|
| int16 | 1 | 0 | 3 | 1 | 15 | 8 | 4 see-also |
| int1a | 43 | 0 | 13 | 1 | 58 | 20 | 17 see-also, 2 version, 9 parent |

The 9 `parent` closures: 7 to the written children of `0x1A/0xB1`, 2 to the entries of
`0x1A/0xB1/0x0C` and `0x1A/0xB1/0x0D`, which this slice does not write; `--partial` counts
them as owed.

## Callees

Decisions added, none changed:

- `dosbox-x:J3_GetMachineCode` engine
- `dosbox-x:InitRtc` engine
- `dosbox-x:RtcUpdateDone` engine
- `dosbox-x:ReadCmosByte` none:accessor
- `dosbox-x:WriteCmosByte` writes
- `dosbox-x:TandyDAC_Handler` open
- `dosbox-x:Tandy_TransferInProgress` none:accessor
- `dosbox-x:Tandy_SetupTransfer` engine
- `dosbox-x:IO_WriteD` engine
- `dosbox-x:IO_ReadD` none:accessor
- `dosbox-x:IO_ReadW` none:accessor
- `dosbox-x:IO_WriteW` writes
- `dosbox-x:PCI_IsInitialized` none:accessor
- `dosbox-x:PCI_GetPModeInterface` none:accessor

Header `engine` names added: int16 `J3_IsJapanese`, `J3_GetMachineCode`; int1a `IO_Write`,
`IO_Read`, `IO_ReadB`, `CALLBACK_Idle`, `InitRtc`, `RtcUpdateDone`, `Tandy_SetupTransfer`,
`IO_WriteD`.

int16's header `covers` was widened to name the calls this slice adds.

## Documents

- Found and used: Ralf Brown's Interrupt List, release 61 (already in the sources):
  `INTERRUP.D` for `0x16/0x51` and `0x16/0x55` and for the time, RTC and Tandy sections of
  INT 1Ah; `INTERRUP.E` for the PCI BIOS sections.
- Added to the document table: none.
- Missing, with their entries `source: emulator` and `searched` filled: the ETen call
  `INT 16/AH=DBh`, the J-3100 calls `INT 16/AH=F0h` to `F6h`, and the `INT 1A/AH=B1h`
  dispatch. No document table row was needed.
- NEEDS-OCR: none.

## Old entry wrong

- `0x1A/0x81`: the old dictionary had no documentation source. Ralf Brown's list release 61
  documents it at `INTERRUP.D` 6393-6400 as `AX=8100h`; the entry is written official.
- `0x16/0x55`: the old dictionary had no documentation source and described only a log line.
  The list documents `AX=5500h`, `AX=55FEh` and `AX=55FFh`; the entry is written official
  with all three sections.

## Audit

One `opt-postwork-auditor` pass (sonnet) over `rows review` of the 28 entries. Four findings,
all verified by reading and all fixed:

1. `0x1A/0xB1/0x02` row 12: "DX:CX" reversed the pair; the code compares CX high and DX low.
2. `0x1A/0xB1/0x02` row 12: "256 device entries of bus 0" was wrong; the loop runs
   `i=0..0x100`, so the last entry is bus 1 device 0.
3. `0x1A/0x82` row 5: the doc says `AX=8100h`, not `AH=81h`.
4. `0x1A/0x04` row 8: the row said PC DOS "hooks the call"; the doc says "similar, though not
   identical means".
