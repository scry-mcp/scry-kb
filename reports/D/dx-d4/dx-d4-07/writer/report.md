SLICE
dx-d4-07, lane dx-d4, dictionary `ports` (scope `ibm-pc`), ports 0330h-038Fh. Official source: Ralf Brown's list, `rbil61:PORTS.B`. Emulator: DOSBox-X.

WRITTEN
30 of 30 entries, 316 rows (199 `doc`, 117 `dosbox-x`), 596 quotes, all stamped by the tool.

Ids: `ibm-pc:port:0x330..0x333`, `0x330..0x33F`, `0x334..0x337`, `0x338`, `0x338..0x33F`, `0x340`, `0x340..0x34F`, `0x340..0x357`, `0x340..0x35F`, `0x348..0x357`, `0x34C..0x34F`, `0x352`, `0x35A..0x35B`, `0x35F`, `0x360..0x367`, `0x360..0x36F`, `0x36B`, `0x36C`, `0x370..0x377`, `0x378`, `0x378..0x37A`, `0x378..0x37F`, `0x37C..0x37F`, `0x380..0x38C`, `0x380..0x38F`, `0x384..0x387`, `0x388..0x389`, `0x388..0x38B`, `0x388..0x38F`, `0x38C..0x38F`.

NOT WRITTEN
None.

CHECK
`rows check --partial …/pkg/knowledge_rows/ports.json` on the whole dictionary: exit 0 ("TOTAL entries 210, items 5218, open 0, faults 0"). The same check over my 30 ids: exit 0. One read-only audit (`opt-postwork-auditor`, sonnet) read all 30 entries; ten findings verified, nine stood and were fixed (row citations that pointed one block off, a range not in the source, a model list the lines do not carry, an `agrees` whose citation did not show the port hop, an OPL3-mode qualifier, place notes that stopped short of the handler install). One finding did not stand: the PS/2 model list it quoted had already been corrected before the file it read.

DOCUMENTS
None found or added; Ralf Brown's list is the official document and was already in the corpus. No NEEDS-OCR.

OLD ENTRY WRONG
None: the old dictionary held no entry for any of these keys, so no sentence contradicted the lines.

QUESTIONS
One, with the row it blocks. A port section that says "0388 R- status" reads naturally as a `read` row, and then the emulator owes a verdict. Where DOSBox-X implements it correctly (the AdLib entry, row on 0388h status), an `agrees` may only cite lines that are themselves a listed item of a declared region, so the verdict would have to declare `OPL_Read` and `Module::PortRead` as function regions and close every item of two dispatcher bodies. I wrote those rows as `is` descriptions and told the emulator's side through `place` notes instead, which is what the sibling entries in this dictionary do. Is that the intended reading, or should such a row carry a `read` subject and a declared handler region?

CALLEES
None added or changed.

---

Resumen en cristiano: las 30 entradas de puertos del tramo 0330h-038Fh están escritas, comprobadas (salida 0) y auditadas por un lector independiente; sus hallazgos se corrigieron en su mayoría. Los ficheros `review-ports.txt`, `counts.md` y `times.tsv` están en la carpeta del tramo.