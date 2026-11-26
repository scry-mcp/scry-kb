El cierre ya estaba hecho: la auditoría terminó, verifiqué sus tres hallazgos, los corregí y completé los ficheros. El informe final es el del mensaje anterior.

- **Auditoría:** los tres hallazgos eran ciertos y están corregidos.
  - El `m_im = 0` de la línea 704 estaba en `device_start` (lo leí en z80.cpp) y ahora la cita incluye su cabecera.
  - La fila 8 de la entrada `0x66` ahora cita las líneas 906-908.
  - Los ocho veredictos "llama a la dirección" citan también la línea del opcode.
- **Check:** `rows check --partial` y `rows check` sin `--partial` dan exit 0 (9 entradas, 166 ítems, 0 abiertos, 0 fallos).
- **Ficheros en la carpeta del slice:** `review-z80-vectors.txt` (regenerado tras las correcciones), `counts.md` y `times.tsv`.

Un dato que sigue sin comprobar: la decisión `mame:total_cycles: none:accessor` la tomé por cómo la usa `mos6566.cpp`, porque su definición no está en el árbol de MAME fijado.