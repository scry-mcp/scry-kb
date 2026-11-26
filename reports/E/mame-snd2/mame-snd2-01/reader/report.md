SLICE mame-snd2-01

Leí 92 filas y 41 cierres. Cuento los veredictos por separado.

| | ok | over | agrees-no | unfollowed-no |
|---|---|---|---|---|
| Filas (92) | 80 | 12 | 0 | 0 |
| Cierres (41) | 37 | 0 | 2 | 2 |

Los ficheros están en la carpeta `reader`: `reader.tsv` con los 133 veredictos, y `times.tsv`. Cada línea de `reader.tsv` son cinco columnas: diccionario, id de la entrada, fila o cierre, veredicto y la evidencia.

Todo lo que no es `ok`:

- **`over`, filas con "operators" (11 filas).** La frase dice "a note's four operators", pero las líneas citadas dicen "four data set one note" y no mencionan operadores. Tampoco lo encontré leyendo alrededor.
  - `ym2151:register:0x40..0x5F`, filas 1, 2 y 3 (datasheet 112-113, 119-121, 112 y 119).
  - `ym2151:register:0x60..0x7F`, fila 1 (211-213).
  - `ym2151:register:0x80..0x9F`, filas 1 y 3 (167-170, 198-200).
  - `ym2151:register:0xA0..0xBF`, fila 1 (174-177).
  - `ym2151:register:0xC0..0xDF`, filas 1 y 3 (123-125, 181-185).
  - `ym2151:register:0xE0..0xFF`, filas 1 y 4 (189-192, 207-209).
- **`over`, `ym2151:register:0x20..0x27`, fila 3.** Dice "self-feedback level of the operator", pero las líneas 152-153 solo dicen "FL level" y 3 bits (true around: `datasheet:YM2151.raw.txt` 151, 140-142).
- **`agrees-no`, `chip:device:ym2151`, cierre de la fila 5.** Las líneas `ymfm_opm.cpp` 440 y `ymfm_fm.ipp` 1444 devuelven `m_status` enmascarado. No nombran los bits de timer A y B. Eso está en `ymfm_fm.ipp` 1510-1513, que citan otras filas.
- **`agrees-no`, `ym2151:register:0x08`, cierre de la fila 1.** Las líneas 159-161, 1423 y 844 solo decodifican y pasan cada bit de slot a `keyonoff` del operador. El almacén que enciende o apaga el slot no está citado (true around: `ymfm_fm.ipp` 519-522, `m_keyon_live`).
- **`unfollowed-no`, `chip:device:ym2151`, fila 16.** `ymfm_opm.cpp` 416 es el cuerpo entero de `ym2151::reset`. El motor (`ymfm_fm.ipp` 1219-1238) no llama a ninguna escritura externa. El único write a CT está en `ymfm_opm.cpp` 491, así que la llamada citada no es por donde pasaría el comportamiento. Es un `absent` sobre `ymfm_opm.cpp` 413-417.
- **`unfollowed-no`, `ym2151:register:0x1B`, fila 3.** Mismo caso que la anterior.

Dos observaciones, ambas `ok`:
- En los registros 0x28 y 0x30, el cierre de cada fila cita la misma línea (`ymfm_opm.h` 202), que mezcla el key code y la fracción.
- La impresión de `rows review` corta las líneas largas del datasheet. En 0x08 y 0x1B, y en las filas 3 y 4 del dispositivo, comprobé la línea completa en la captura.