# dx-int10-01 counts

Entries written: 28 of 28 (int10 dictionary). Not written: none.

Rows: 177 by `doc`, 58 by `dosbox-x` (place 29, differs 16, absent 7, extra 6).

Verdicts by class, per doc row owing one: agrees 18, unfollowed 86; differs and absent notes as above.

Callees added: IO_WriteB (writes), CURSOR_POS_COL and CURSOR_POS_ROW (none:accessor), INT10_GetSinglePaletteRegister and INT10_GetOverscanBorderColor (open); engine (header list and table): INT10_SetCursorShape, SetTrueVideoMode, Mouse_BeforeNewVideoMode, Mouse_AfterNewVideoMode, INT10_SetVideoMode, INT10_SetDOSVModeVtext, DOSV_GetVtextMode, DOSV_FillScreen, J3_IsCga4Dcga, INT10_SetJ3ModeCGA4, INT10_SetCursorPos, INT10_SetActivePage, INT10_ScrollWindow, INT10_ReadCharAttr, INT10_WriteChar, INT10_SetBackgroundBorder, INT10_SetColorSelect, INT10_PutPixel, INT10_GetPixel, INT10_TeletypeOutput, ResetACTL, the palette setters and getters of AH=10h, and the DAC functions named in the parent entry.
Callees changed: real_writeb, real_writew, mem_writeb from none:accessor to writes.

Documents: Ralf Brown's list only (already present). For the AH=10h parent entry (source: emulator) IBM's PS/2 and PC BIOS Interface Technical Reference exists on bitsavers as a scan: NEEDS-OCR.
