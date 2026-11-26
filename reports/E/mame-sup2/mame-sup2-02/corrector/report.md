SLICE: mame-sup2-02 (lane mame-sup2). Cuatro entradas del lector no pudieron cerrarse del todo (ver KEPT y QUESTIONS); el resto está corregido.

FIXED (43 de 44 veredictos no `ok`):
- `upd1990a-commands`, 0x0B a 0x0E (4): frase recortada a lo que dice la línea ("has the code [1, 0, 1, 1]", etc.).
- `upd1990a-commands`, 0x0F fila 9 (1): cita ampliada con el enum de modos (`upd1990a.h` 76-91) y la decodificación paralela (`upd1990a.cpp` 198-205).
- `z80sio-commands` 0x00 fila 2 (1): región y cita ampliadas a 10649-10650, para incluir la cabecera de la Tabla 13.
- `z80sio-device` (2): fila 7 reescrita, porque la captura pierde el primer elemento. El `agrees` de 1125 pasa a una fila `extra` nueva (14).
- `z80sio-ports` (5):
  - una frase cortada;
  - una `unfollowed` pasa a `agrees` (902);
  - citas añadidas para "the reverse of cd_ba_r" y "cd_ba_w".
- `z80sio` (30), por familias:
  - las cabeceras de tabla de WR0 (filas 13, 14, 15 y 17) y de RR1 fila 4, citadas;
  - los patrones de bits de WR3, WR4 y WR5, ahora con el enum como región citada;
  - WR1: "CS" corregido y verdicts rehechos por mitades;
  - WR0 filas 2 y 7 cerradas sobre el almacén (1636), con una fila `is` nueva (18) para el segundo byte;
  - RR0: DCD y D6 pasan a `differs` (filas 39 y 29), "if enabled" ajustado, y llamadores de `set_tx_empty` citados;
  - RR2: citas ampliadas y la fila 5 pasa a `differs` sobre la fila 4.

KEPT (1): `z80sio` RR0 `agrees` de la fila 4 ("D1 siempre 0 en el canal B"). El lector tiene razón en que 690 y 710 solo muestran la imagen del canal A, pero la ausencia en B abarca todo el fichero y un `agrees` no puede citarla. Queda sobre 690 y 710.

CHECK (`rows check --partial`, código de salida del propio comando):
- `upd1990a-commands`: 0
- `z80sio-device`: 0
- `z80sio`: 0
- `z80sio-ports`: 0
- `z80sio-commands`: 0
- `upd1990a` y `upd1990a-device` (no míos): 0

ALSO CHANGED (filas que ningún lector refutó):
- `z80sio` 0x00 escritura, fila 7: la frase pasa a "WR0 stores D2-D0…", cerrada sobre el almacén. El `agrees` de 1580 se cierra como `structure`.
- `z80sio` 0x01 escritura, fila 7: la frase pasa a "WR1 stores D7…" (regla del bit almacenado), cerrada sobre 1709. Es la misma causa que la del "agrees mame 7" que sí refutó el lector.
- `z80sio` 0x05 escritura: región nueva 2539-2544 y `differs` nuevo (fila 16).
- Tabla de llamadas `callees.json`: añadida `mame:set_tx_empty` = `open`, sin cambiar ninguna decisión previa.

QUESTIONS (reglas del check que bloquean filas):
- `z80sio` RR0 fila 4: un `agrees` no puede citar una ausencia de todo el fichero. Se queda sobre 690 y 710.
- `z80sio` WR1 escritura, fila 14: que el bit a 0 signifique Wait solo lo muestra el log de 1715. Un `agrees` no puede citarlo, porque son una llamada y una rama sin efecto. Queda en 335-343.
- `z80sio` WR0 escritura, fila 2: la entrega del segundo byte al registro elegido es un `switch` de llamadas que cada entrada de registro cierra por su cuenta. Por eso va en una fila `is` (18) y no con veredicto. Pido confirmación de que ese uso de `is` es aceptable.

Ficheros dejados: `corrector/corrections.tsv` (44 líneas, una por veredicto no `ok`) y `review-<dictionary>.txt` regenerados para los cinco diccionarios.