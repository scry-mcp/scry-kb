SLICE
dx-d4-04, dictionary `ports` (lane dx-d4), keys 0170h-0237h: 30 entries of `entries.tsv`, written into `pkg/knowledge_rows/ports.json` (now 120 entries, the 90 of earlier slices untouched).

WRITTEN
30 of 30: `0x170..0x176`, `0x170..0x177`, `0x170..0x17F`, `0x178..0x179`, `0x178..0x17F`, `0x1CE..0x1CF`, `0x1E8..0x1EF`, `0x1F0..0x1F7`, `0x1F0..0x1F6`, `0x1F8`, `0x1F9..0x1FF`, `0x200`, `0x200..0x20F`, `0x200..0x2FF`, `0x208..0x209`, `0x208..0x20A`, `0x20C..0x20F`, `0x210..0x217`, `0x210..0x211`, `0x218..0x219`, `0x218..0x21A`, `0x220..0x223`, `0x220..0x227`, `0x220..0x228`, `0x220..0x22F`, `0x22B`, `0x22C`, `0x22F`, `0x230..0x233`, `0x234..0x237`.

NOT WRITTEN
None. No `merged.tsv`: every listed key is its own list section; three keys hold two or three sections of the same range (0170h-017Fh, 01E8h-01EFh, 0220h-022Fh) and each is one entry whose region quotes all of its sections.

CHECK
`rows check --partial ports.json`: exit 0, 120 entries, 3016 items, 0 open, 0 faults. `rows review` of the 30 entries: exit 0.

DOCUMENTS
The official document is Ralf Brown's list (`rbil61:PORTS.B`), already in the tool. Nothing found, added or missing; no `NEEDS-OCR`.

OLD ENTRY WRONG
I read no old entry text (the old dictionary was only a pointer), so I cannot claim a contradiction. Two things the list itself corrects against the dispatch line: `entries.tsv` spells keys with four digits (`0x0170..0x0176`) while the tool's canonical spelling is three (`0x170..0x176`), and the section 0220h-022Fh that `entries.tsv` names "Soundblaster PRO 2.0" is two list sections with the same range, PRO 2.0 and PRO 4.0, so the entry covers both.

QUESTIONS
One friction, not a rule I think wrong: when a row carries any quote over 12 lines, the tool stops counting that row's claims entirely, and the report shows only the resulting `OPEN` items (in the 01F0h-01F7h entry, 96 of them) plus a single line "quote 1: X-Y is N lines, over 12". The row that caused it is named, but the hundred open items read as if the region were wrong; it cost most of this slice's fix cycles. A note on the row ("its claims are dropped") beside those OPEN lines would point at the cause. A separate observation: an entry whose ports a device answers may still need a `place` row, and one whose evidence is an absence (a blocked read) also needs it, so every port entry carries one.

CALLEES
None added and none changed; `callees.json` is as it was.

Files left in the slice folder: `build_d4_04.py` (the entry builder, same form as the neighbouring slices'), `review-ports.txt`, `counts.md`, `times.tsv`. The audit (`opt-postwork-auditor`, sonnet) reported two findings, both verified in the code and fixed: the ATI note's universal now cites `SVGA_Setup_Driver`'s `case SVGA_ATI`, and the two CoZet `agrees` closures now also cite `IO_ReadB` 526-537, whose `return retval` hands back the byte.