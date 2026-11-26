Todo cerrado y verificado. Informe final del slice:

---

**SLICE** — `dx-g7-gus-02`, diccionario `gus` (Gravis UltraSound, registros indexados del GF1), emulador `dosbox-x`.

**WRITTEN** — 28 de 28 claves de `entries.tsv`. 21 entradas tocadas en `pkg/knowledge_rows/gus.json`:
- 13 entradas propias: `0x08`, `0x09`, `0x0A`, `0x0B`, `0x0C`, `0x0D`, `0x0E`, `0x10`, `0x41`, `0x42`, `0x45`, `0x49`, `0x4C`.
- 2 entradas con rango que cubren 4 claves: `0x43..0x44` y `0x46..0x47`.
- 11 alias de lectura fusionados en su entrada de escritura, anotados en `merged.tsv`: `0x80..0x85` → `0x00..0x05` y `0x89..0x8D` → `0x09..0x0D`. Las seis entradas `0x00..0x05` son de otra slice: les añadí una fila de lectura y su veredicto, nada más.
- Cabecera: añadidas las 14 franjas oficiales de las secciones que cubre esta slice; `title` y `covers` ahora nombran también los registros globales.

**NOT WRITTEN** — Ninguna.

**CHECK** — `gus`: `rows check --partial` → **rc=0** (43 entradas, 0 ítems abiertos, 0 faltas; 413 líneas oficiales, 0 sin dueño). `slice_complete.py` → rc=0.

**DOCUMENTS** — Ninguno nuevo. Se cita `GUS-Lowlevel-Toolkit-222.raw.txt`, ya en `pkg/knowledge_index/datasheets.json`. Ningún `NEEDS-OCR`.

**OLD ENTRY WRONG** — El listado antiguo daba al registro `0x10` por documentado; el ToolKit no lo nombra en ningún sitio (su tabla global va de 41 a 4C), así que va como `source: emulator` con `searched`. Y las claves de lectura no son entradas aparte: el documento da una sola sección por pareja, titulada «(8,88)» y similares, de ahí las fusiones.

**QUESTIONS** — Una limitación del lister, no de una regla: `case: ["0x89"]` no reconoce como final de case un `if/else` cuyas dos ramas hacen `return`, así que la región se traga todos los cases siguientes. Por eso las lecturas usan regiones `lines`, donde el lister no lista llamadas ni `state`; la fila afectada es la de lectura de `0x09` (y sus pares).

**CALLEES** — Ninguna decisión añadida ni cambiada.

**PARKED** — La auditoría de lectura encontró cuatro defectos en entradas que no son de esta slice y que no he tocado: `0x20B` fila X (los cursores 0 de IRQ y DMA no son «none»: la tabla los marca inválidos y el código conserva el valor anterior), `0x20B` fila Y (`ChangeIRQDMA` es un cerrojo de un solo uso, no una ventana del ciclo siguiente), `0x20A` fila 1 (`sb2xa` es el byte de estado de AdLib, no un comando) y `0x20F` fila X (un InterWave sin mezclador ICS también devuelve `02h`). Quedan para la slice que los escribió.