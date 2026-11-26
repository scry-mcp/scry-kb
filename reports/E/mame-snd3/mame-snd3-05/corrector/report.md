**SLICE** mame-snd3-05 (diccionario `ym2610`, 22 entradas, `0x70..0x7F` a `0x160..0x16F`)

**FIXED** (16 líneas del lector, en 12 entradas)
- "Across the full width of the table" (7 filas, en `0xA0`, `0xA8`, `0x102`, `0x110`, `0x118`, `0x120` y `0x128`): el texto pasa a "una celda sin divisiones que contiene X" y la cita se amplía a las líneas de toda la celda.
- Latch de `0xA0..0xAF` (`0xA0` fila 3, `0xA4` fila 3, `0xAC` fila 3): se cita el `else` (159-163 de `ymfm_opn.cpp`) que hace condicional la copia.
- `0xB4..0xB7` fila 9: se cita la condición `IsOpnA` (64-68), `opna_registers` (255) y la clase `ym2610` (645-650).
- `0xB4..0xB7`, tres `agrees` rechazados por el lector (L/R, filas 1, 3 y 6): ninguna línea dice izquierda o derecha. Quité los `agrees` y cerré esas filas con tres notas `differs` nuevas (filas 11, 12 y 13). Dicen lo que sí muestran las líneas: los bits 7 y 6 alimentan `output.data[0]` y `[1]`.
- `0x100` fila 7: se cita el `if (m_playing)` (125-132).
- `0x130..0x13F` fila 4: borrada. Era el veredicto de la fila 1, y ahora el `agrees` de la fila 1 cita también `ymfm_opn.h` 158.

**KEPT** (6; la regla de la herramienta que lo impone está en la línea)
- `0x140`, `0x150` y `0x160`, filas 101 y 102 de cada una:
  - Estas entradas son `source: emulator`, y `rows.py:464` y `rows.py:477-481` solo les dejan notas `extra` o `place`, más filas sobre `is` y `write`.
  - Una fila `doc` necesitaría citar las líneas 604 y 614-617. `official.py:147` rechaza una línea de la captura que tienen dos entradas, y esas líneas ya son de `0x130..0x13F`.
  - Esas líneas dibujan el banco A1=1 como un bloque "FM (CH3,CH4)" y no nombran ningún registro de nivel total, escala de clave, ataque, AM o decaimiento.

**CHECK** `ym2610`: `rows check --partial` sobre todo el diccionario termina en exit 0 (50 entradas, 0 faltas, 0 abiertos).

**ALSO CHANGED**
- `0xA8..0xAB` fila 3: añadí la cita de `ymfm_opn.h` 206. La frase dice que MAME lee 0xA8, y eso solo lo muestra `multi_block_freq` en esa línea, que el lector había usado sin que estuviera citada.
- `0xA0` y `0xB4`: cambié cierres, porque las notas ahora reclaman esas líneas. En `0xA0` quité el cierre `decode` de 155. En `0xB4` pasé 2036 y ipp 1417 de `agrees` a `structure`.

**QUESTIONS**
- ¿Hay una forma de que `0x140..0x16F` tengan fila `doc` sobre el banco A1=1 sin poseer las líneas de `0x130..0x13F`? Hoy no. Si el lector sigue pidiendo `differs` o `agrees` en esas filas, hay que cambiar la herramienta o reasignar la propiedad de esas líneas.
- Un `differs` sobre izquierda y derecha en `0xB4` describe una limitación de lo que muestran las líneas, no una divergencia observable de MAME. No hay clase `unfollowed` aplicable aquí.

Los ficheros están dejados: `corrector/corrections.tsv` (22 líneas) y `review-ym2610.txt` regenerado en la carpeta del slice.