# dx-bios-02 counts

Entries written: 28 of 28 (int15). Not written: none.
- 26 official (Ralf Brown's list), 2 `source: emulator` (the two dispatchers with no list section: ibm-pc:call:0x15/0xC2 and ibm-pc:call:0x15/0x53).

Rows by party: doc 278 (78 on `is`, 200 owing a verdict), dosbox-x 154.

DOSBox-X notes by `vs`: place 37, absent 50, extra 25, differs 42.
Closures: agrees 125, unfollowed 12, parent 24, preamble 34, key 26, see-also 22, layout 10, version 2.
Verdicts on doc rows: agrees (closures), unfollowed (closures), differs and absent (notes); no row carries two classes.

Callees added to the table: 34 (none changed): mem_writed, MEM_BlockCopy, CPU_SetFlags as `writes`; KEYBOARD_AUX_DevStatus, KEYBOARD_AUX_Resolution, KEYBOARD_AUX_SampleRate, Mouse_ChangePS2Callback as `open`; the rest `engine` or `none:accessor` (list in work/callees_added.txt). The `engine` names were also added to the header `engine` list of int15.json.

Documents: Ralf Brown's list only (already in the table); none added, none missing, no NEEDS-OCR.

Sources read at the pins: bios.cpp and keyboard.cpp of the working checkout equal the pin; mouse.cpp of the working checkout does NOT (25 lines inserted before line 339), so every mouse.cpp line number here is the pin's.
