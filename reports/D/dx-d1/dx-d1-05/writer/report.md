**SLICE**: dx-d1-05 — diccionario `keys`, 24 entradas: de `pageup` a `z` y los tres botones del ratón. Escritas en `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-d1/pkg/knowledge_rows/keys.json`; medidas y revisión en la carpeta de la slice.

**WRITTEN**: 24 de 24. `keys:input:pageup, period, q, quote, r, return, right, rightbracket, s, semicolon, slash, space, t, tab, u, up, v, w, x, y, z, mouse-left, mouse-right, mouse-middle`. Las 21 de teclado llevan dos filas `doc` sobre la tabla de códigos de Ralf Brown (líneas 656-699 de `INTERRUP.A`), una nota `place` y un `agrees` sobre su `case` de `KEYBOARD_AddKey1` (con la región 1879-1880 cuando la tecla es extendida). Las tres del ratón son `source: emulator` con `searched`, porque la lista solo trae los códigos 7Dh/7Eh de los teclados Amstrad y ningún botón central.

**NOT WRITTEN**: ninguna.

**CHECK**: `rows check --partial keys.json` → código 0. Total de la diccionario: 80 entradas, 374 items, 0 abiertos, 0 faltas.

**DOCUMENTS**: ninguna descargada ni añadida; se usó la captura ya presente de Ralf Brown. Sin NEEDS-OCR.

**OLD ENTRY WRONG**: `entries.tsv` no traía diccionario antiguo (columna vacía), así que no hay contradicción que reportar.

**QUESTIONS**: dos, y las dos son de lectura, no fallos del check. Primera: para el tipo `input`, la enmienda dice `source: emulator` por regla, pero esta diccionario lleva 56 entradas selladas como `source: official` con filas `doc` sobre la tabla de la lista; seguí esa forma en las teclas y usé `emulator` solo donde la lista no habla del asunto (los botones). Segunda: las notas `extra` del ratón se justifican porque la región oficial de esa entrada no existe, aunque la tabla de la lista menciona "left mouse"/"right mouse" como códigos de teclado Amstrad; lo digo en `searched` para que el lector lo vea.

**CALLEES**: ninguna decisión añadida ni cambiada; las entradas no citan llamadas que la tabla tenga que decidir.

El auditor independiente encontró dos fallos reales en el primer borrador de las tres entradas del ratón: una fila `place` nombraba la rama AUX sin citar su guarda, y una condición ("con el puerto AUX activo") no estaba en ninguna línea citada. Corregidos citando la guarda (línea 1218 del pin) y las líneas `case`, y la fila `place` ahora solo dice lo que muestran sus dos pares `switch`/`case`; el check sigue en 0 tras el cambio.