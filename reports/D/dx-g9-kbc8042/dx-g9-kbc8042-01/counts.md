# kbc8042, slice dx-g9-kbc8042-01

This slice is 28 of the lane's 36 listed entries: the ports, the port-64h command set and the
keyboard commands. Slice dx-g9-kbc8042-02 holds the other eight, the PS/2-mouse commands
(0xE6..0xEC) and 0xFF.

## Entries

- Written: 28, every entry closing under `rows check`.
  kbc8042:register:0x60, 0x61, 0x62, 0x64, 0x20, 0x90, 0xA7, 0xA8, 0xA9, 0xAA, 0xAB, 0xAD,
  0xAE, 0xC0, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xE0, 0xF0, 0xED, 0xEE, 0xF2, 0xF3, 0xF4, 0xF5,
  0xF6.
- Not written: none of this slice's list.

## Rows

- 92 rows: 61 of the document, 31 of dosbox-x.
- Notes of dosbox-x by class: 17 `differs`, 13 `extra`, 1 `absent`, 0 `place`.
- Closures: 15 `agrees` (the emulator's verdict on a doc row), 1 `unfollowed`, 76 `structure`,
  1 `key`, 1 `layout`.
- One entry is `source: emulator` (0x90, the 90h-9Fh command), with `searched` naming the five
  places; the rest are official.

## Callees

Added to `callees.json`: KEYBOARD_AddBuffer, KEYBOARD_Add8042Response, KEYBOARD_SetPort60,
KEYBOARD_SetLEDs, KEYBOARD_Reset (each `writes`); KEYBOARD_ResetDelay, KEYBOARD_TransferBuffer,
PIC_AddEvent, PIC_RemoveEvents, PIC_DeActivateIRQ, PIC_ActivateIRQ, On_Software_CPU_Reset,
TIMER_SetGate2, PCSPEAKER_SetType, ChangeMouseReportRate, AUX_Reset, UpdateKeyboardLEDState,
KEYBOARD_AUX_Event, Mouse_PS2ResetFrame (each `engine`); TIMER_GetOutput2, PIC_FullIndex
(`none:accessor`); fmod (`none:libc`); CPU_Raise_NMI (`engine`).

Changed: MEM_A20_Enable, from `engine` to `writes`, because it sets the guest's A20 gate and the
D1 verdict closes on it as an effect.

## Documents

- Found: IBM Personal System/2 Hardware Interface Technical Reference, May 1988, on bitsavers
  (mirror copy downloaded). It is the maker's guide, and the IBM document that lists the whole
  port-64h command set.
- Added to the package's document table as `PS2-HITR.raw.txt`, captured with `pdftotext -raw`
  26.10.0, text layer, class `maker-guide`; the PDF and the capture are in
  `~/.local/state/scry/documents/`.
- Ports 61h and 62h are not the controller's and the maker's guide does not describe them; those
  two entries quote the list's port file (`rbil61:PORTS.A`), as the list is the official source
  for a PC port.
- NEEDS-OCR: none.
- Tried and not used: the IBM PC/AT Technical Reference (Mar86) documents 20h, 60h, AAh, ACh,
  ADh, AEh, C0h, D0h, D1h, E0h and F0h-FFh only; the PS/2 Common Interfaces volume (Oct90) adds
  no 90h-9Fh; neither has the command 0x90. No document was added for either.

## What the dictionary still owes when the lane is whole

- The header's `official` ranges, `documents` and `engine` must merge with slice 02's entries.
- The document table row lives in the lane's package (`pkg/knowledge_index/datasheets.json`) and
  has to be promoted to scry-core's table when the dictionaries move into the repository.
- Two commands the list left out, because a register key has no port: the port-64h command 0x60
  (write the command byte, documented at 9596-9611 of the capture) and the port-60h keyboard
  command 0xF0 (select the scan-code set), whose numbers are already the data port's and the
  pulse command's. A reader who asks for 0x60 gets the data port.
