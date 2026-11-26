SLICE
dx-d1-02, lane dx-d1, dictionary `memory` (kind `memory`, scope `ibm-pc`), emulator dosbox-x. Dictionary written at `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d1/pkg/knowledge_rows/memory.json`; review, counts, merged keys and times in the slice folder.

WRITTEN (8)
- ibm-pc:memory:0x00..0x3FF — interrupt vector table
- ibm-pc:memory:0xA0000..0xAFFFF — EGA/VGA graphics buffer
- ibm-pc:memory:0xB0000..0xB7FFF — MDA text buffer
- ibm-pc:memory:0xB8000..0xBFFFF — CGA text buffer
- ibm-pc:memory:0xC0000..0xC7FFF — video BIOS
- ibm-pc:memory:0xC8000..0xCBFFF — BIOS extension area
- ibm-pc:memory:0xF0000..0xFFFFF — system BIOS
- ibm-pc:memory:0x9FC00..0x9FFFF — extended BIOS data area

24 rows (15 `doc`, 9 `dosbox-x`), 29 quotes; verdicts: 8 `place`, 1 `extra`, no `agrees`/`unfollowed`/`differs`/`absent` (every `doc` row is `on: is`, which owes no verdict); closures over the list: 3 `see-also`.

NOT WRITTEN
None.

CHECK
- `memory` with `--partial`: rc=0
- `memory` whole: rc=0
- In both: 8 entries, 54 items, 0 open, 0 faults.

DOCUMENTS
None found, none added, no NEEDS-OCR. The official document is Ralf Brown's list, already at its pin (`rbil61:MEMORY.LST`); no datasheet applies to a memory area.

OLD ENTRY WRONG
- The listed key `0xB0000..0xB7FF` cannot exist: it is a range that runs downward (B0000 > B7FF), and the area it names, the MDA/Hercules window, ends at B7FFF. Written as `0xB0000..0xB7FFF`; `merged.tsv` records `memory	0xB0000..0xB7FF	0xB0000..0xB7FFF`.
- The listed ids use `memory:memory:<key>`; the siblings in the same folder are scoped `ibm-pc` (their entries.tsv ids are placeholders too, e.g. `irqs:irq:0x00` against the real `ibm-pc:irq:0`). I used `ibm-pc`, so the ids are `ibm-pc:memory:<key>`.
- Extended BIOS data area: no line of the list names the default address 9FC00–9FFFF. The entry rests on the list's EBDA section (the segment word at 0040:000E and the IBM format table), which describes the area's contents and pointer, not its address. This is the one entry whose official region does not itself name the key's address.
- BIOS extension area: the only official section inside C8000–CBFFF is the hard disk BIOS (`MEM C800h:0000h`). The entry keeps the lane's name and states what that section says.

QUESTIONS
None: no rule of the check blocked a row.

CALLEES
None added or changed. The dictionary cites DOSBox-X only through `lines` regions, which the lister reads as list sections, so no call reaches the callee table.