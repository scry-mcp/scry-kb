El slice está cerrado. Dejo una nota: el directorio de trabajo temporal `/tmp/nesbuild` quedó vacío y no pude borrarlo (la comprobación de seguridad bloquea `rmdir` bajo `/tmp`); solo queda la carpeta, sin ficheros.

```
SLICE
mame-e2-sound-05, lane mame-e2-sound. Dictionary `nes_apu` (register), source `emulator`
(no official document). Files: pkg/knowledge_rows/nes_apu.json, callees.json (one line added),
mame-e2-sound-05/{review-nes_apu.txt, counts.md, times.tsv}.

WRITTEN (23 of 23, 108 rows, 223 quotes)
nes_apu:register:0x4000:write, 0x4001:write, 0x4002:write, 0x4003:write, 0x4004:write,
0x4005:write, 0x4006:write, 0x4007:write, 0x4008:write, 0x4009:write, 0x400A:write,
0x400B:write, 0x400C:write, 0x400D:write, 0x400E:write, 0x400F:write, 0x4010:write,
0x4011:write, 0x4012:write, 0x4013:write, 0x4015:write, 0x4015:read, 0x4017:write.

NOT WRITTEN
None. No merged.tsv: every listed key is written as its own entry.

CHECK
nes_apu.json --partial: rc 0 (entries 23, items 136, open 0, faults 0).
nes_apu.json whole: rc 0. Red control (falsified digest): rc 1, row named.
rows review: rc 0, in review-nes_apu.txt.

DOCUMENTS
Found: none. Added to the table: none. NEEDS-OCR: none.
Searched and recorded: mame header (no document), maker page (none), bitsavers
components/ricoh/ (1988 and 1993 data books downloaded and extracted; neither names the
2A03/RP2A/2A07), archive.org (community write-ups only), datasheetarchive (unrelated parts).

OLD ENTRY WRONG
There was no old dictionary (entries.tsv's path column is empty). The list's names are wrong
in places and the dictionary uses the correct ones: 0x4008 is the triangle's linear counter
and hold flag, not "triangle length"; 0x400C is the noise volume/duty register, not "noise
length"; 0x400F is the noise length register, not "noise freq high"; 0x400A/0x400E carry the
period low byte. Also, in MAME the cases `0x4009` and `0x400D` compare the offset with the full
address and are unreachable (the map passes offsets relative to the start), so a write to
either port stores nothing; both entries say so.

QUESTIONS
None. No row is blocked by a rule I believe wrong. Two things worth knowing, not blocking:
an `engine` callee is counted as "owed elsewhere" (1 in 0x4015 read, 2 in 0x4017) and the
whole check still passes; and the subject set for a register forces rows about the envelope
or the length counter onto "when" or "is", which is a little less precise than "envelope" would
be.

CALLEES
Added: mame:apu_dpcmreset -> open (static helper with its body in nes_apu.cpp; the body is a
region of the 0x4015 write entry). Nothing else changed.
```

Una nota más, fuera del informe: la auditoría de un pase (lector ciego, sonnet) devolvió 11 hallazgos; los verifiqué leyendo las líneas citadas y los 11 se sostenían, así que los corregí todos (el detalle está en `counts.md`, sección *Audit*). El más serio: dos filas del triángulo atribuían al contador lineal comportamientos que el condicional de la línea 322 no da, y una fila del DMC describía al revés los topes del acumulador.