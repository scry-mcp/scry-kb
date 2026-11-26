SLICE mame-vid-01 (lane mame-vid). He terminado la lectura; el resultado completo está en `reader/reader.tsv` y `reader/times.tsv`.

**Las tres entradas de 5313 no se pudieron leer.** No existe ningún diccionario `sega315_5313-device` ni `sega315_5313` en `pkg/knowledge_rows`, y no hay ficheros `review-sega315_5313*.txt`. Son estas tres entradas de mi lista:
- `chip:device:sega315_5313`
- `sega315_5313:register:0x00..0x03` (data port read)
- `sega315_5313:register:0x00..0x03` (data port write)

No les doy veredicto, y no aparecen en `reader.tsv`.

**Leído:** 182 filas y 71 cierres `agrees`, de 3 diccionarios 5124 (13 entradas). No hay cierres `unfollowed`.

**Veredictos (253 en total):** ok 225, over 18, vs 3, agrees-no 7. No hay wrong, party, unfollowed-no ni unreadable.

Cada línea que no es `ok` va como diccionario / entrada / fila. Todos los números de línea son de `src/devices/video/315_5124.cpp`.

`over`:
- device / `chip:device:sega315_5124` fila 102: "Sega VDP sound device"; las líneas 2095-2097 solo muestran `SEGAPSG(config, m_snsnd, ...)` (true around: `sn76496.h:34`).
- `sega315_5124` / `0x00:read` fila 101: "whatever came before"; las líneas 713/716/719 no muestran que no se mire el acceso previo (true around: 705-722).
- `sega315_5124` / `0x00:write` fila 103: "marks the palette for refresh"; la 1925 solo pone `m_cram_dirty` (true around: 1855-1859, 1901-1909).
- `sega315_5124` / `0x03` fila 101: "hcount_latch function"; el nombre está en la línea 454, fuera de 456-457 (true around: 454-458).
- `sega315_5124-regs` / `0x100` (R0) fila 101 y `0x101` (R1) fila 101: "display mode selects"; las líneas 340/342 y 339/341 solo declaran M1 a M4 (true around: 336-358).
- `sega315_5124-regs` / `0x101` (R1) fila 102: "setting it changes the display"; la 1191 solo guarda `m_sprite_zoom_scale` (true around: 1216, 1283, 1408).
- `sega315_5124-regs` / `0x102` (R2) fila 102: "On the 315-5124" y "rows 16 and up repeat"; hace falta la línea 1080 (true around: 1010-1015, 1080).
- `sega315_5124-regs` / `0x103` (R3) fila 101 y `0x104` (R4) fila 101, `0x105` (R5) fila 101 y `0x106` (R6) fila 101: el contexto "in mode 4" / "On the 315-5124" sale del nombre de la función, no de la línea citada.
  - R3: true around 1024-1027.
  - R4: true around 1036-1039.
  - R5: true around 1129-1132, 1262-1278 (también "X and tile pairs").
  - R6: true around 1141-1144.
- `sega315_5124-regs` / `0x107` (R7) fila 101: "In text mode" y qué nibble es texto o fondo; el `if` de la línea 1649 queda fuera (true around: 1636-1652).
- `sega315_5124-regs` / `0x108` (R8) fila 101: "starts earlier by R8/8 columns" y "move the picture right" necesitan la 1074 (true around: 1074).
- `sega315_5124-regs` / `0x108` (R8) fila 102: "at the start of each line"; la 576 sola no lo dice (true around: 565-577).
- `sega315_5124-regs` / `0x109` (R9) fila 101: "first line of the active display"; falta la 643 (true around: 643-651).
- `sega315_5124-regs` / `0x10A` (R10) fila 101: la cuenta "0xC0 da 0 en la primera línea de borde inferior" necesita la recarga en 679 y las 192 líneas activas (true around: 596-662, 679).
- `sega315_5124-regs` / `0x10B..0x10F` fila 101: "masks ... in the constructor"; la línea 251 pasa un 0x0f posicional, y que sea `reg_num_mask` lo dice la firma (true around: 259-265).

`vs` (extra que debería ser `differs`, porque una línea oficial habla del mismo sujeto):
- `sega315_5124-regs` / `0x102` (R2) fila 103: la base de R2 para alturas distintas de 192; las filas oficiales 1-9 (líneas 519-530) hablan de la base del mapa de pantalla.
- `sega315_5124-regs` / `0x105` (R5) fila 103: el uso de bits de R5 por debajo del modo 4; las filas oficiales 1-3 (líneas 538-544) hablan de la base de la tabla de atributos de sprites.
- `sega315_5124-regs` / `0x106` (R6) fila 102: el uso de bits de R6 por debajo del modo 4; las filas oficiales 1-3 (líneas 548-552) hablan de la base de patrones de sprites.

`agrees-no`:
- `sega315_5124` / `0x00:write`, agrees fila 3: la línea 835 solo hace `m_addr += 1`. Falta la 1920, `address = m_addr & m_cram_mask`, que dice que esa dirección es la de Color RAM.
- `sega315_5124` / `0x01:write`, agrees fila 13: falta la 887, `reg_num = data & m_reg_num_mask`; la 896 solo indexa con él.
- `sega315_5124` / `0x01:write`, agrees fila 16: falta la 1920; la 1924 solo guarda en `address`.
- `sega315_5124-regs` / `0x101` (R1), agrees fila 7: las líneas 518-522 y 530-534 no dicen cuál es la interrupción de línea y cuál la de VBLANK. Falta lo que las identifica: la 515 (`m_pending_hint || m_hint_occurred`) y la 527 (`STATUS_VINT`).
- `sega315_5124-regs` / `0x106` (R6), agrees filas 2 y 3: las líneas 1304-1305 suman 256 al número de tile. Que eso sea "el segundo 8K" necesita `tile << 5`, en la línea 1410.
- `sega315_5124-regs` / `0x10A` (R10), agrees fila 9: las líneas 679 y 653-662 muestran recarga y cuenta atrás. Que `$FF` "apaga" las interrupciones necesita las 192 líneas activas (643-646, 108).

Tiempos: inicio 1795359165, fin 1795359465 (`times.tsv`).