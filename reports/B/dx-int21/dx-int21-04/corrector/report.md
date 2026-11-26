SLICE: dx-int21-04 (dictionary `int21`, 28 entries, 61 reader lines not `ok`).

FIXED (59)
- Rows whose sentence said "a DOS 2 call" (or "a DOS 3.0 call") while the quoted line says "DOS 2+" / "DOS 3.0+" were reworded to match: 0x21/0x43/0x00 1, 0x21/0x43/0x01 1, 0x21/0x44/0x00 1, 0x21/0x44/0x01 1, 0x21/0x44/0x06 1, 0x21/0x44/0x07 1, 0x21/0x44/0x08 1, 0x21/0x45 1, 0x21/0x46 1, 0x21/0x47 1, 0x21/0x48 1, 0x21/0x49 1, 0x21/0x4A 1, 0x21/0x4C 1, 0x21/0x4E 1.
- "on success" quotes widened to the enclosing `if`: 0x21/0x43/0x00 7, 0x21/0x46 10, 0x21/0x4A 11, 0x21/0x4E 35, 0x21/0x4F 8.
- Values that lived in `include/dos_inc.h` were cited: 0x21/0x44/0x01 10 (458), 86 (446), 0x21/0x44/0x08 8 (732-743 + 446), 0x21/0x44/0x11 10 (dos.cpp 2386 + 446-450), 0x21/0x4E 25 (693), 31 (464).
- Order or whole-body quotes widened: 0x21/0x44 1-2, 0x21/0x44/0x00 17, 0x21/0x44/0x09 7, 14, 16, 0x21/0x44/0x0A 8, 0x21/0x44/0x0D 16, 0x21/0x4A 10, 0x21/0x4B 27, 0x21/0x4C 4, 6, 10, 0x21/0x4E 23, 34, 36, 37, 38, 39.
- Sentences trimmed to what the lines carry: 0x21/0x44 0, 0x21/0x43 0 and 1, 0x21/0x4B 25 (CX "not among the arguments"), 0x21/0x4C 13, 14, 0x21/0x4D 1, 0x21/0x4E 12, 18, 22, 29.
- Note class corrected: 0x21/0x44/0x06 13 `absent` → `differs` on row 8, on lines 714-718.

KEPT (2)
- `0x21/0x4E` closure `agrees dosbox-x 16`: the offsets are only in the struct at `include/dos_inc.h` 708-712, and `rows check` refuses a header line as an `agrees` ("its lines hold no effect, only no listed item"); adding it produced that fault, so the closure stays on the stores at `dos_classes.cpp` 515-526.
- `0x21/0x4E` closure `agrees dosbox-x 20`: same refusal for `include/dos_inc.h` 716-725; the closure stays on `dos_classes.cpp` 543-548.

CHECK
- int21: `rows check --partial` exit 0 (TOTAL entries 113, open 0, faults 0).

ALSO CHANGED
- `0x21/0x44/0x0A` row 9, no reader refutation: its "Bit 14 is never set, since DX is the fixed 8000h" rested on line 758 alone, the same slip the reader found in row 8, so the quote was widened to 757-760 (the whole case).

QUESTIONS
- The check's `agrees` rule rejects a declaration, so a verdict about a memory layout cannot cite the struct whose field order and sizes fix every offset; this blocks the two kept closures. The stores close the item, but only the struct shows 00h/01h/0Ch. Either the reader's demand or the rule has to give.