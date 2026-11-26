SLICE mame-sup2-01: 117 filas leídas (24 `doc` del dispositivo, el resto de registros y comandos, más las notas de MAME) y 46 cierres. Eso son 22 entradas en 3 diccionarios, con 163 veredictos en `reader/reader.tsv` y los tiempos en `reader/times.tsv`.

Veredictos: ok 150, over 10, vs 2, agrees-no 1; wrong, party, unfollowed-no y unreadable 0.

Lo que no es `ok`:

- `upd1990a-device`, `chip:device:upd1990a`, fila 14, `over`: "In the 3-bit command mode" no está en las líneas 331-332 (cierto alrededor: `datasheet:uPD4990A.raw.txt:330-332`).
- `upd1990a-device`, `chip:device:upd1990a`, `agrees mame 21`, `agrees-no`: las líneas 159-165 solo muestran el bucle de acarreo. Los 8192 Hz del contador de segundos se fijan en `upd1990a.cpp` 353-354 (`div` 4.0, `from_hz(clock()/div)`), que no está citado.
- `upd1990a-device`, `chip:device:upd1990a`, fila 27, `vs`: la frase es correcta, pero la clase no. La línea oficial 480 ("In the test mode, data is output to the DATA OUT pin...") habla de DATA OUT en modo test, así que debería ser `differs` o `agrees` sobre la fila 19, no `extra`.
- `upd1990a`, `0x02` (`stb_w`), fila 6, `over`: las líneas 194-195 y 365 muestran el flanco y el almacén de `m_stb`, pero no el latch del comando (cierto alrededor: `upd1990a.cpp:197-204`). Además es discutible como `vs`, porque la línea oficial 274 habla de latch con STB.
- `upd1990a`, `0x03` (`clk_w`), fila 4, `over`: las líneas 380-381 solo muestran el flanco. "shifts" no está citado, y el desplazamiento solo ocurre con `m_c == MODE_SHIFT` (cierto alrededor: `upd1990a.cpp:385-404`). También discutible como `vs`, por la línea oficial 314.
- `upd1990a`, `0x03` (`clk_w`), fila 5, `vs`: la línea oficial 320 (fila 2 de `data_out_r`, mismo diccionario) ya dice que DATA OUT es la salida del registro de desplazamiento, que es el sujeto de esta `extra`.
- `upd1990a`, `0x03` (`clk_w`), fila 6, `over`: la línea 453 dice "In this mode". "serial command transfer mode" sale de las líneas 447-449 (cierto alrededor: `datasheet:uPD4990A.raw.txt:447-453`).
- `upd1990a-commands`, `0x01`, filas 5 y 6, `over`: la línea 491 es una fila de tabla y no dice "In test mode" (cierto alrededor: `datasheet:uPD4990A.raw.txt:479-491`).
- `upd1990a-commands`, `0x02`, fila 7, `over`: las líneas 396-397 solo dan los códigos. Los nombres Register Hold, Register Shift y Time Read salen de las líneas 376, 383 y 401 (cierto alrededor: `datasheet:uPD4990A.raw.txt:376,383,401`).
- `upd1990a-commands`, `0x02`, fila 10, `over`: las líneas 261-269 llaman a `set_time` con `m_time_counter[5]` pero no muestran la condición de 3 bits. "even with the 3-bit command" descansa en `max_shift` de la línea 257 (cierto alrededor: `upd1990a.cpp:257-269`).
- `upd1990a-commands`, `0x03`, filas 7 y 8, `over`: la línea 493 es una fila de tabla y no dice "In test mode" (cierto alrededor: `datasheet:uPD4990A.raw.txt:479-493`).