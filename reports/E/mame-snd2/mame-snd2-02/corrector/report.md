SLICE: mame-snd2-02

FIXED: 14. Todas las líneas del lector que no eran `ok` quedaron corregidas. Corregí la frase o el quote, y no debilité ninguna afirmación verdadera.
- `ymopn-device`, `ym2203`:
  - fila 13: quité "second table", que las líneas no muestran.
  - fila 19: la clase pasó de `extra` a `differs` sobre la fila 8, porque la línea 121 nombra el rango legible 00 a 0F. Quité el `agrees` de la fila 8 sobre 754-759 para que la fila tenga una sola clase.
  - fila 20: añadí `ymfm_opn.h:121` (`REG_MODE = 0x27`) al quote.
  - fila 21: ahora dice cuál es la diferencia (`device_reset` solo llama al reset del chip y no lee ningún nivel de IC), sobre el cuerpo entero 207-210.
- `ymopn-device`, `ym2608`:
  - fila 19: amplié el quote a 1001-1007 para incluir el comentario "embedded ROM".
  - `agrees` de la fila 10: añadí la nota `extra` fila 20 (máscara de banderas de timer y bit de ocupado, con `opn.h:129` y `ymfm_mame.h:117`). Es el mismo patrón que `ym2203` fila 18.
- `ymopn-device`, `ym2610`:
  - fila 1: añadí `opn.h:129` al quote.
  - fila 3: la frase usa ahora los nombres de los `case`.
  - filas 4 y 6: añadí `opn.h:710`.
- `ymopn-device`, `ym2612` fila 1: añadí `opn.h:129`.
- `ym2203`, registro 0x07 fila 6: la frase cita los accesores y `choffs`, y quité "channels A to C", que es del datasheet y no de las líneas.
- `ym2203`, registro 0x27: fila 6, añadí `ymfm_fm.ipp:1578-1582`; fila 8, añadí `opn.h:121`.

KEPT: 0 filas.
- En `ym2203` fila 20 y `ym2608` fila 19 el lector apuntaba además a una posible clase `vs`. Arreglé el defecto `over` y dejé `extra`, porque la línea oficial no habla de esas cosas (estado de canal/operador/contadores SSG en el primer caso, direcciones ADPCM-A en el segundo). Está escrito en `corrections.tsv`.

CHECK (`rows check --partial`):
- `ymopn-device`: exit 0 (4 entradas, 329 items, 0 faltas).
- `ym2203`: exit 0 (18 entradas, 409 items, 0 faltas; 69 líneas oficiales quedan a cargo de otra slice, como antes).

ALSO CHANGED (filas que ningún lector refutó):
- `ymopn-device`, `ym2608`: nueva fila 20 (la nota `extra`, ya descrita arriba).
- `ymopn-device`, `ym2203`: se eliminó el cierre `agrees` fila 8 (754-759).
- Repasé el resto de `agrees`, negaciones y notas `extra` de la slice buscando los mismos fallos (valores numéricos con solo el nombre en las líneas, nombres del datasheet que las líneas no tienen, `extra` sobre algo que una línea oficial ya nombra). No encontré más. Lo dejé tal cual en `ym2608` fila 18, porque su fila oficial 11 no delimita un rango como lo hace la línea 121 del YM2203.

QUESTIONS: ninguna.

Archivos en `.../mame-snd2-02/`: `corrector/corrections.tsv` (14 líneas) y `review-ymopn-device.txt` / `review-ym2203.txt`, regenerados.