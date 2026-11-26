He terminado. El diccionario `lpt` queda escrito en `pkg/knowledge_rows/lpt.json`, con la revisión, las medidas y los tiempos en la carpeta de la rebanada. La auditoría de un lector independiente devolvió once hallazgos: corregí siete (frases que decían de más, dos `agrees` cuyo cierre era medio cuerpo, un `extra` mal clasificado y una frase sobre el puerto de control que ignoraba la rama sin impresora) y dejé cuatro como están porque la regla del mandato manda decir que el bit se guarda y cerrar en el almacenamiento.

SLICE: dx-g9-lpt, slice dx-g9-lpt-01, dictionary lpt (kind register, scope lpt), emulator dosbox-x.

WRITTEN: 9 entries: lpt:register:0x278, lpt:register:0x279, lpt:register:0x27A, lpt:register:0x378, lpt:register:0x379, lpt:register:0x37A, lpt:register:0x3BC, lpt:register:0x3BD, lpt:register:0x3BE. 45 doc rows, 34 dosbox-x notes (place 15, differs 12, extra 6, absent 1), 28 doc rows with a verdict (agrees 16, differs 11, absent 1) in 20 agrees closures. No merged.tsv: each listed key is an entry's exact key.

NOT WRITTEN: none.

CHECK: lpt.json (--partial) exit 0. TOTAL entries 9, items 269, open 0, faults 0.

DOCUMENTS: found, already in the tool: Ralf Brown's Interrupt List, release 61, PORTS.B (sections PORT 0278-027A, PORT 0378-037A, PORT 03BC-03BF and tables P0658/P0659). Added to the document table: none. NEEDS-OCR: none. No maker datasheet was sought: the entries are the PC parallel port's registers and the list's port file is the document the kinds table gives a port, as the ports dictionary does.

OLD ENTRY WRONG: none; there was no old dictionary (the fifth column of entries.tsv is empty and the lane's folder held only callees.json).

QUESTIONS: none. Two notes on the rules as they stand, neither blocking a row:
- The kinds table gives a `register` dictionary "the documents' declared ranges", while this register dictionary rests on the list's port file. `rows check` accepts `rbil61:` regions for any kind, so nothing is blocked; the wording does not say it.
- The purpose rule ("a row about the purpose of a stored bit is closed on the store") reads in 0x3BE as an `agrees` on the store for bits 5 and 3; for bit 4 I wrote `differs` because the store happens and the interrupt provably never does (`CPrinterRedir::handleUpperEvent` is empty and no PIC call exists in the parport sources). If the rule is meant to forbid that, say so and I will turn it back to an `agrees`.

CALLEES: none added or changed. Every emulator region is a `lines` section, so every line is a `list` item and no call is owed a callee decision; the lane's callees.json is untouched.

Un aparte para ti: `CParallel` guarda `irq` y nada lo lee, así que un lector de `parport.cpp` puede creer que el puerto levanta una interrupción; es un resto muerto del emulador, no de este diccionario.