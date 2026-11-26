SLICE: dx-int10-01 (dictionary `int10`, 28 entries). Todas las quejas del lector están corregidas y no he mantenido ninguna.

FIXED: 49
- Eran 45 `over` y 4 `agrees-no`. El detalle de cada una está en `corrector/corrections.tsv`.
- **Filas `P` (place):** el quote ahora incluye la línea del `case` que la frase nombra, la 219 y la etiqueta de la subfunción en las de 0x10/0x10/xx. En 0x09 y 0x0A la frase dice "last argument", porque `showattr` no está en las líneas.
- **0x00, filas 8 y 9:**
  - La 8 ya no dice "text overlay".
  - La 9 se parte en dos. La 9 queda con la rama `J3_IsCga4Dcga` y cita `int_dosv.cpp` 2724-2727, que da su condición. El resto pasa a una fila 10 nueva.
- **0x01, fila 12:** queda con las condiciones de 1214 y 1216. El salto de 1229 pasa a una fila 13 nueva, con la condición de 1227.
- **0x04, filas 3 a 6 y 0x0B, filas 1 a 8 y 10:** el quote lleva la línea que da el contexto (2138, 2324, 2331, 190 y 193).
- **0x10/0x07, fila 4 y 0x10, fila 1:** se añadieron 255-256 y 233.
- **0x03, `agrees` de la fila 5:** la entrada ahora tiene `INT10_SetCursorShape` como región, y el resto de esa función cierra como `parent` hacia 0x10/0x01. El `agrees` cita 137 y `int10_char.cpp` 1213.
- **0x05/0x81, 0x82 y 0x83, `agrees` de la fila 2:** las tres entradas tienen ahora el cuerpo entero de `case 0x05` como región. El `agrees` cita la etiqueta con su local y la escritura al puerto 0x3DF y a BIOS data (166-167). Los otros sub-cases y la línea 169 cierran como `parent` hacia sus dueños.

KEPT: 0

CHECK:
- `int10`, solo las 28 entradas de la slice: `check --partial` sale con exit 0 y 0 faults.
- `int10`, diccionario entero: exit 1. Las 3 faults son de `0x10/0x12/BL=0x10` (1) y `0x10/0x12/BL=0x20` (2), que no están en mi `entries.tsv` y no las toqué.

ALSO CHANGED (filas que ningún lector refutó):
- 0x0F fila 8: la negación "Only" ahora cita el cuerpo entero (214-217).
- 0x10/0x10/0x03 fila 8: el quote pasa a 220-231, para que MCGA quede en las líneas citadas.
- 0x0B: los cierres `unfollowed` de las filas 3, 4, 6, 7 y 8 llevan ahora la etiqueta del `case`. El quote de la fila 10 añade la línea 193 (`case 0x01`).
- 0x01 fila 12: "0x3E" pasa a `0x1E|0x20`, que es lo que dicen las líneas.
- 0x00 fila 10: la frase se acorta a lo que hace la rama `else` y no repite la fila 5 del documento.
- La tabla de callees no cambió; es idéntica byte a byte.

QUESTIONS: ninguna.

El diccionario solo cambió en las 28 entradas de la slice. `review-int10.txt` está regenerado en la carpeta de la slice, con solo esas 28 entradas; antes incluía las de 0x12.