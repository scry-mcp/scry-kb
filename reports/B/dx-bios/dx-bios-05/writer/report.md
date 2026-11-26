SLICE

`dx-bios-05`, lane `dx-bios`, dictionary `int1a` in `lanes/dx-bios/pkg/knowledge_rows`, emulator declared: `dosbox-x`.

WRITTEN

2 entries of `int1a`:
- `ibm-pc:call:0x1A/0xB1/0x0C` (pci write config word)
- `ibm-pc:call:0x1A/0xB1/0x0D` (pci write config dword)

Ten rows each: six `doc` rows from Ralf Brown's list (`INTERRUP.E` 8851-8866 and 8868-8883), and four dosbox-x notes each (`place`, `extra` for the write through ports 0CF8h/0CFCh, and two `differs` for CF always cleared and AH never 87h). The two entries were added after `0x1A/0xB1/0x0B`; the parent entry `0x1A/0xB1` already handed both case bodies on with `parent` closures, whose owners now exist. No existing entry was rewritten.

The read-only audit read every row against its lines and returned four findings. Two stood (one class, in both entries): an eleventh row, "AH becomes 00h" as `extra`, is not `extra`, since official line 8859/8876 speaks of that value, and a verdict on doc row 3 would have put a second class beside the `differs` there. Two more stood as a whole-body citation gap: the "rather than checked" clause in each `differs` note cited the mask and the flag clear but not the case tail. Fixed: the extra row is dropped, and each `differs` note now cites its whole case body (3284-3289 / 3290-3295).

NOT WRITTEN

None.

CHECK

`rows.sh check --partial .../pkg/knowledge_rows/int1a.json` rc=0: 22 entries, 665 items, open 0, faults 0.

DOCUMENTS

None found, added or missing. These are DOS/BIOS calls, whose official document is Ralf Brown's list, already pinned; no datasheet was opened and no OCR was needed.

OLD ENTRY WRONG

None contradicted. The old `scry-knowledge/1` entries agree with the lines where they speak; the lines add two facts the old text omitted: the register number must be a multiple of 2 (0x0C) or of 4 (0x0D) below 0100h, and the stack and flags notes.

QUESTIONS

None.

CALLEES

None added, none changed. The table already held `IO_WriteD = engine`, `IO_WriteW = writes` and `CALLBACK_SCF = writes` for dosbox-x, and both entries use them as they stand.

One defect found on the way and not fixed, because it belongs to other slices: the sibling entries `0x1A/0xB1/0x08`, `0x09`, `0x0A` and `0x0B` carry the same "AH becomes 00h" row marked `extra`, which the same reading rejects. It is recorded in `counts.md`.