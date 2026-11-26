**SLICE**
dx-bios-02, lane dx-bios, dictionary `int15`, emulator dosbox-x.

**WRITTEN**
28 of 28. They sit in `pkg/knowledge_rows/int15.json`, next to the 7 entries that were already there.
- Plain calls: 0x15/0x4F, 0x83, 0x84, 0x86, 0x87, 0x88, 0x89, 0x8A, 0x90, 0x91, 0xC3, 0xC4.
- PS/2 pointing device: 0x15/0xC2 (dispatcher) and 0xC2/0x00 to 0xC2/0x07.
- APM: 0x15/0x53 (dispatcher) and 0x53/0x00 to 0x53/0x05.
- The two dispatchers (0xC2 and 0x53) are `source: emulator`. Ralf Brown's list has no section for either dispatch. Their `searched` lists are incomplete: for 0x53 the maker, bitsavers and archive.org places say "not searched by this writer". The coordinator should confirm them.

**NOT WRITTEN**
None.

**CHECK**
- `int15.json` with `check --partial`: exit 0 (35 entries, 2520 items, 0 open, 0 faults). That is my 28 plus the 7 already there.
- `int13.json` with `check --partial` after my callee additions: exit 0, so no regression there.
- Owners for the APM calls written by other slices (06, 07, 08, 0A, 0B, 0D, 0E, 0F, 10, 13) are counted as owed under `--partial`.
- Audit: one `opt-postwork-auditor` pass on sonnet over `rows review`, 28 entries read. I verified each finding by reading and fixed the ones that stood:
  - "never stores AH" over code that stores whole AX (0x84, 0x88).
  - "never reads offset 0x15 / 0x1D" over dword reads that are masked (0x87).
  - A `differs` note that matched the document (0x53/0x02, 0x53/0x03), now an `agrees`.
  - The 0xC2/0x07 handler-stack rows, wrongly `absent`: the call is made in `mouse.cpp`, so they are now `is` rows, plus a `place` note quoting the pinned `mouse.cpp`.
  - Others of the same kind.
- The audit reasoned only over text. I did not re-run it after the fixes.

**DOCUMENTS**
Ralf Brown's list only, already in the table. None added, none missing, no NEEDS-OCR.

**OLD ENTRY WRONG**
None found. I read the old entries only after writing, for comparison. Two old entries were less complete than the lines: 0xC2/0x01 and 0xC2/0x05 say "defaults", but `AUX_Reset` stores sample rate 80 and resolution 1, where the document says 100 Hz and 4 counts/mm. I wrote that as a `differs` note.

**QUESTIONS**
1. The tool's DOSBox pin is not the checkout's working tree for `mouse.cpp`: the working tree has 25 extra lines before line 339. A writer who reads the checkout gets wrong line numbers for it. `bios.cpp` and `keyboard.cpp` are identical to the pin.
2. A closure may not cite lines of another file that no listed item sits in ("closes no listed item"). To prove a row through a callee in another file I had to make the callee `open` and add its function as a region of the entry.
3. `unfollowed` is red on any line that also holds a store, such as `reg_bx = Func()`. `agrees` accepts that line, but it only proves the store. This is why `KEYBOARD_AUX_DevStatus` and its siblings are `open`.
4. 0xC2/0x05 and 0xC2/0x00 row "AH=05h no device handler installed": I closed it `unfollowed` on the `Mouse_SetPS2State(true)` call. The cause (no callback installed) lives in a callee in another file, which this entry does not follow.
5. 0x89: I limited the official region to the call and its GDT table (5681-5707). The generic descriptor tables 00501-00505 (5709-5768) are not in any entry of this slice; they describe x86 descriptors, not the call. If the coordinator wants them in, they need their own entry or `layout` closures.
6. 0x89 finding for the coordinator: DOSBox-X writes BH to port 0x21 and BL to port 0xA1, the reverse of Ralf Brown's BL=IRQ0, BH=IRQ8. I wrote it as two `differs` notes.

**CALLEES**
- 34 decisions added, none changed.
  - `writes`: mem_writed, MEM_BlockCopy, CPU_SetFlags.
  - `open`: KEYBOARD_AUX_DevStatus, KEYBOARD_AUX_Resolution, KEYBOARD_AUX_SampleRate, Mouse_ChangePS2Callback. Each has its function as an extra region of 0xC2/0x06 or 0xC2/0x07.
  - `engine`: IO_ReadB, CALLBACK_Idle, CPU_LGDT, CPU_LIDT, CPU_SET_CRX, CPU_JMP, Mouse_SetPS2State, KEYBOARD_AUX_Write, KEYBOARD_SetAUXActive, KEYBOARD_ClrBuffer, KEYBOARD_AUX_LowerIRQ, Mouse_PS2SetPacketSize, Mouse_PS2SetSamplingRate, KEYBOARD_AUX_GetType, Mouse_AutoLock, APMBIOS_connected_already_err, CPU_HLT, APM_BeginSuspendedMode. Each was also added to the header `engine` list of `int15.json`.
  - `none:accessor`: mem_readb, mem_readd, mem_readw, JOYSTICK_IsEnabled, JOYSTICK_GetMove_X, JOYSTICK_GetMove_Y, CPU_GET_CRX, MEM_TotalPages, PIC_FullIndex.
- `APM_BeginSuspendedMode=engine` was added only so the dispatcher's `parent` closure over case 0x07 has no open call. The slice that writes 0x53/0x07 may change it to `open`.
- Left as it was: `mem_writeb` is `none:accessor`, a decision from the int21 lane. That is why 0x83 and 0x86 cite `mem_writed` stores and not the `mem_writeb` ones.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-bios/dx-bios-02`:
- `review-int15.txt`
- `counts.md`
- `times.tsv`
- `work/`: my build scripts and specs (`work/spec/`, `build.py`, `merge.py`), and the callee list `work/callees_added.txt`.