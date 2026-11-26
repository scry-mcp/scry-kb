SLICE
dx-g7-gus-03, lane dx-g7-gus, dictionary `gus` (Gravis UltraSound ports and GF1 registers), emulator dosbox-x. Two register entries.

WRITTEN
2 entries: `ibm-pc:register:0x8E` (active voices, read; 4 rows) and `ibm-pc:register:0x8F` (IRQ source, read; 8 rows). The tool ids them by the dictionary's scope, not its name, so the `entries.tsv` ids `gus:register:0x8E` / `0x8F` do not resolve. Dictionary header also edited: official ranges 1099, 1101 and 1303-1341 added to the toolkit capture, `covers` now says read aliases 0x80-0x8F.

NOT WRITTEN
None.

CHECK
`rows check gus.json --partial` → rc=0. All 45 entries, 0 open, 0 faults; 0x8E rows 4 / items 5, 0x8F rows 8 / items 38. Run without `--partial` it exits 1 on one fault that is not mine and was there before: entry `ibm-pc:register:0x307` closes a `parent` naming `ibm-pc:register:0x43`, which is no entry (the range is keyed `0x43..0x44`). I did not edit another slice's entry.

DOCUMENTS
The Lowlevel ToolKit 2.22 capture already in `~/.local/state/scry/documents/` and in the document table was the official source; nothing added, nothing missing, no NEEDS-OCR.

OLD ENTRY WRONG
The old names say "Active channel count register (read)" and "General channel IRQ status register (read)". The capture's table calls the pair "Active Voices" and "IRQ Status (Voice independent)", and its section is "IRQ Source Register - (F,8F)". The count reading is also off: the document's value is the number of voices less one, and DOSBox-X returns that in bits 4-0 with bits 7-5 forced high.

QUESTIONS
None that block a row. One judgement call worth the coordinator's note: my two `extra` notes (0x8E's returned byte, 0x8F's clearing of the 2X6 bits) have subjects that another entry of the dictionary documents (the bit layout sits in 0x0E's region; the 2X6 bits in 0x206's). The reader's stricter phrasing ("no official line of the entry or of the dictionary speaks of its subject") would want `differs` there, but `differs` must name a doc row of this entry and this entry has none on those subjects, so `extra` was the only class the check accepts.

CALLEES
Added `dosbox-x:CheckVoiceIrq: "engine"`. An `engine` decision only closes a call when the name is also in the dictionary header's `engine` list, so `CheckVoiceIrq` was added there too. No existing decision changed. One audit pass (opt-postwork-auditor, sonnet) returned three findings; one stood and was fixed (0x8E row 2 now says "reports the Active Voices register" instead of "returns the count"), one was rejected after reading (0x8F row 3's read-only half is shown by the second `agrees` place, `nothing` over the write default case).