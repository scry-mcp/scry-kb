Done. All edits are in the dictionary, `rows check --partial` is green, and both required files are in the slice folder.

SLICE
dx-d4-08, the `ports` dictionary, entries 0390h-03FFh; 16 reader lines that were not `ok`, all of them corrected.

FIXED (16)
- `0x3BC..0x3BF` N: quote widened to dosbox.cpp 4648-4654 (the `#if C_PRINTER` printer default), parport.cpp 45, 202-206 and 240-247; the sentence now states the default type and the base the handlers are installed at, and no longer infers "no handler at 03BC-03BF" from the base array alone.
- `0x3C6..0x3C9` 1: trimmed to the header 5286 ("DAC REGISTERS"); the PEL mask/address/data roles live in rows 2, 4, 7, 10.
- `0x3CA..0x3CD` M: quote 163-167 (read_p3cc's tail) replaced by vga_misc.cpp 168-172, which is read_p3ca's body.
- `0x3CE..0x3CF` 5: trimmed to "a 4-bit color number in bits 3-0"; PORTS.B never says the compare is used in read mode 1.
- `0x3D0..0x3D3` 1-4: "CRT index and data" are not in 5613-5618; the four rows now say what those lines say (mirrors of 03D4/03D5, and a read/write of one acts as a read/write of the other).
- `0x3D6..0x3D7` 1, 3, 4: the same slip, same fix against 6520-6525.
- `0x3F0..0x3F7` 4, 6, 7: trimmed to the port-map line (8117, 8125, 8130); the bit lists they had copied are rows 19, 22, 23, which quote 8223-8233, 8257-8268, 8271-8283.
- `0x3F0..0x3F7` Q: the sentence named `fdc_baseio_w`; case 4 at floppy.cpp 2653 is in `fdc_baseio_r` (2628), so the note now names it.
- `0x3F8..0x3FF` O: quote added for dosbox.cpp 4527-4530 (serial1 defaults to dummy), serialport.h 441, serialport.cpp 1129-1133 (base from that table) and 1186-1191 (handlers installed at base); the sentence now says exactly that.

KEPT (0)

CHECK
ports: `rows check --partial` exit 0, "TOTAL entries 240, items 7001, open 0, faults 0".

ALSO CHANGED (rows no reader refuted)
None. I re-read every negation and every `place` note in the slice for the two slips the reader found (a sentence naming a role its port-map line does not carry; a note claiming a default or an install from a declaration alone). The other candidates, `0x3C0..0x3C7` P, `0x3BC..0x3BF` M and `0x3F0..0x3F1` M, hold: their quotes do show the install they claim.

QUESTIONS
None about the check. One environment note: the pinned checkout `~/Code/dosbox-x-presence` that `rows.sh` reads disappeared mid-run and later came back; I ran the check and the review both through `rows.sh` (after it returned) and directly against `~/Code/dosbox-x` at pin `2a43c73`, and both gave exit 0 and the same quote digests.

Files: `corrections.tsv` and the regenerated `review-ports.txt` in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d4/dx-d4-08/`.