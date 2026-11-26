Ya estaba hecho todo lo de este paso. Los tres hallazgos del auditor los verifiqué leyendo las líneas y los corregí. Acabo de volver a lanzar la comprobación: sale rc=0, "TOTAL entries 24, items 408, open 0, faults 0". No he repetido la auditoría tras las correcciones.

**SLICE**
mame-cpu-01, lane mame-cpu, diccionario `m68000-vectors`, emulador mame.

**WRITTEN**
24 de 24: m68000:vector 0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37.
- Filas: 71 de doc y 32 de mame.
- Veredictos sobre filas de doc: 48 `agrees` (177 sitios citados) y 1 `differs`. Las otras 22 filas de doc son `is` y no deben veredicto.
- Notas de MAME: 25 `place`, 6 `extra` y 1 `differs`.

**NOT WRITTEN**
Ninguna.

**CHECK**
- `m68000-vectors`: `rows check --partial` sale con exit 0, "TOTAL entries 24, items 408, open 0, faults 0".
- Lo ejecuto con `mame-cpu-01/rowsx.sh`, no con `rows.sh`. El árbol de MAME fijado no trae los ficheros del m68000 y `rows.sh` terminaría en INVALID.
- Controles en rojo: un digest erróneo sí pone la comprobación en rojo. Una línea que solo es condición, citada como única evidencia de un `agrees`, no la pone en rojo. Dentro de una región `lines` la herramienta acepta cualquier línea de la región como evidencia, así que la corrección de las citas depende del lector y del auditor.
- Auditoría: un pase de `opt-postwork-auditor` (sonnet) sobre `rows review`. Corregí sus tres hallazgos:
  - Vector 3, fila 5: citaba seis llamadas `write_interruptible` sueltas y se dejaba la séptima. La partí en cuatro filas (PC y SR, registro de instrucción, dirección de acceso, palabra de acceso), cada una con las líneas `alu` que muestran qué se escribe.
  - Vector 0, fila 3: no se veía "supervisor". Añadí la línea que pone S.
  - Vector 32, fila 7: "fuerza una excepción" no tenía ninguna línea citada que la lance. Añadí la línea `debugger_exception_hook`.

**DOCUMENTS**
- Añadido: `MC68000UM.raw.txt`, manual de usuario del M68000 de Motorola, clase maker-guide, capa de texto. Viene de la URL de NXP y hay copia en archive.org con el mismo SHA-256.
- El PDF y la captura están en `~/.local/state/scry/documents/` y la fila en `pkg/knowledge_index/datasheets.json`.
- NEEDS-OCR: ninguno.
- El árbol fijado `sources/mame-mame0289` no trae ficheros del m68000. Bajé esos ficheros de la etiqueta `mame0289` a `mame-cpu-01/tree`, que es una copia del árbol fijado más los del m68000. El método quedó probado con `z80.cpp`, byte a byte idéntico al fijado.
- El coordinador debe añadir esos ficheros al árbol fijado o lanzar la comprobación final con ese envoltorio. `mame-cpu-02` también tiene entradas de `m68000-vectors` y se encontrará con el mismo INVALID.

**OLD ENTRY WRONG**
- El diccionario antiguo decía "vector 1, que ningún estado nombra". La fila 1 de la tabla 6-2 del manual es "Reset: Initial PC", así que metí el vector 1 en la entrada 0 como fila `is`.
- La lista de instrucciones privilegiadas del manual dice que MOVE to SR es "(68010 only)". Los manejadores del 68000 en MAME lanzan la violación de privilegio en modo usuario, así que el vector 8 lleva una nota `differs` que cita `move_ds_sr_df`, la forma con fuente de registro de datos.

**QUESTIONS**
1. Una fila de tabla compartida por muchas entradas bloquea los vectores TRAP #1 a #15.
   - El manual tiene una fila para los vectores 32 a 47 y una nota ("TRAP #n uses vector number 32+n").
   - El `check` dice que una línea pertenece a una sola entrada y que el propietario se cierra con `elsewhere`. Quien no es propietario no puede citar esa línea ni dejarla cerrada y a la vez llevar la fila `is` obligatoria.
   - El vector 32 posee las líneas compartidas. Los vectores 33 a 37 son `source: emulator`, con `searched` que dice que el manual da una sola fila de tabla para todos los vectores TRAP (la tiene la entrada 32), más notas de MAME.
   - La slice `mame-cpu-02` (vectores 38 a 47) tropezará con lo mismo. Una regla que dejara a los no propietarios llevar una fila `is` con `links` y sin cita lo arreglaría.
2. Una frase del manual puede nombrar dos vectores, por ejemplo 6.3.5 ("TRAPV and CHK") y 6.3.6 (líneas 1010 y 1111). La di a una entrada y la otra quedó solo con `is` y notas.
   - CHK (vector 6) no tiene fila de doc semántica. Su microcódigo compara con una resta y una prueba de indicadores, y no pude demostrarlo contra la frase con líneas citadas.

**CALLEES**
No añadí ni cambié ninguno. Todas las regiones son secciones `lines`, así que la tabla de callees no se consulta.

Los ficheros están en `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-cpu/mame-cpu-01`: `check-m68000-vectors.txt`, `review-m68000-vectors.txt`, `counts.md` y `times.tsv`.