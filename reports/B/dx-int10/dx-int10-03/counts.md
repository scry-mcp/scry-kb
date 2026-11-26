# Slice dx-int10-03: counts

INT 10h, slice 03 (keys 0x12, 0x13, 0x18 and up), dictionary `int10`, emulators: dosbox-x.

## Entries written: 26

0x10/0x12, 0x10/0x12/BL=0x30, 0x10/0x13, 0x10/0x18, 0x10/0x1A, 0x10/0x1B,
0x10/0x1C, 0x10/0x1C/0x00, 0x10/0x1C/0x01, 0x10/0x1C/0x02, 0x10/0x1D,
0x10/0x4F, 0x10/0x4F/0x00, 0x10/0x4F/0x01, 0x10/0x4F/0x02, 0x10/0x4F/0x03,
0x10/0x4F/0x04, 0x10/0x4F/0x05, 0x10/0x4F/0x06, 0x10/0x4F/0x07, 0x10/0x4F/0x08,
0x10/0x4F/0x09, 0x10/0x4F/0x0A, 0x10/0x50, 0x10/0x50/0x00, 0x10/0x50/0x01

Of the 28 keys dispatched, 0x10/0x12/0x00, 0x10/0x12/0x01 and 0x10/0x12/0x02 are
written as the one entry 0x10/0x12/BL=0x30, because Ralf Brown's list gives them as
one section (V-1012--BL30, one BL value with three AL values) and the key's selector
register is BL, not AL.

0x10/0x12 comes from the pilot's seed, brought to the current rules. Its `searched` and
its parent closures naming the BL variants that no slice wrote are kept; `check`
counts those owners as owed elsewhere under `--partial`.

## Not written: none

## Rows by party (this slice's 26 entries)

- doc: 165
- dosbox-x: 134
- mame: 0 (the dictionary declares dosbox-x only)

Total rows: 299.

## Verdicts by class

- agrees closures: 87
- unfollowed closures: 51
- differs notes: 13
- absent notes: 2
- extra notes: 93
- place notes: 26

Other closures: parent 26, key 45, preamble 25, see-also 23, elsewhere 18,
version 5, build 129.

## The audit of this close

One read-only audit (`opt-postwork-auditor`, sonnet) read `review-int10.txt` whole and
returned two findings, both on entry 0x10/0x4F/0x00. Both were verified against the
quoted list lines and fixed:

- Row 9 listed the VBE/AF fields without their condition. Now says the VBE/AF version
  and accelerated-mode list are present when capabilities bit 3 is set (list lines
  5066-5069).
- Row 10 said "every mode" should be checked through AX=4F01h. The list asks for "any
  mode you intend to use" (list lines 5078-5079); the row now says that.

`check --partial` after the fix: exit 0, TOTAL entries 104, items 4750, open 0, faults 0.

## Callees

None added by this close. The 26 the slice uses were already in `callees.json` and the
dictionary header's `engine` list: INT10_ReadString, INT10_WriteString,
INT10_DisplayCombinationCode, INT10_GetFuncStateInformation, INT10_VideoState_GetSize,
INT10_VideoState_Save, INT10_VideoState_Restore, VESA_GetSVGAInformation,
VESA_GetSVGAModeInformation, VESA_SetSVGAMode, VESA_GetSVGAMode, VESA_SetCPUWindow,
VESA_GetCPUWindow, VESA_ScanLineLength, VESA_SetDisplayStart, VESA_GetDisplayStart,
VESA_SetPalette, VESA_GetPalette, INT10_AX_SetCRTBIOSMode, INT10_AX_GetCRTBIOSMode,
GetSbcsFont, GetSbcs19Font, GetDbcsFont, GetSbcs24Font, GetDbcs24Font,
VGA_DAC_UpdateColorPalette.

The sixteen VESA, video-state and AX CRT BIOS functions and the four INT 10h helpers
are `engine` (the dispatcher's work is quoted; the routine's body is not followed); the
five font lookups are `none:accessor`; VGA_DAC_UpdateColorPalette is `writes`.

## Documents

Found: none new. Every entry of this slice whose subject Ralf Brown's list covers
(0x12's variants, 0x13, 0x18, 0x1A, 0x1B, 0x1C, 0x1D) quotes the list, already in the
sources at its pin. The entries with no official section (0x10/0x4F, 0x10/0x50, and
their children where the list has no section of its own) are `source: emulator` with
`searched` filled: mame-header, maker, bitsavers, archive-org and index.

No datasheet was needed, no scan was met, nothing went to `unreadable.txt`, and no
NEEDS-OCR is raised. The VESA function sections of Ralf Brown's list are used as
official documentation for the ten 0x4F children; the dispatch entry 0x4F itself has no
section of its own and is `source: emulator`, as are 0x50 and its two children (the list
has no AH=50h section; its AH=50h hits belong to other interrupts).

## Old entry wrong

The pilot's seed entry 0x10/0x12 disagreed with the code in one place. Its row 7 said a
DOS-V machine in a CJK video mode turns the cursor off first, without the guard the code
carries: line 70 tests `reg_ah != 0x03` as well. The written row says so.
