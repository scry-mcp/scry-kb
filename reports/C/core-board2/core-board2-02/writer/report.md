El proceso 58528 es un `pytest` de `scry-core-knowledge` que yo no lancé, así que ni lo mato ni lo acepto. Lo menciono en el informe final por si el dueño quiere decidir.

SLICE
core-board2-02 de la lane core-board2. Las 22 entradas están escritas y los tres diccionarios pasan `check`.

WRITTEN (22)
- mc146818: `0x0C`, `0x0D`, `0x0E..0x3F` (3).
- mc6845-device: `chip:device:mc6845` (1).
- mc6845: `0x00` a `0x11` (18).

NOT WRITTEN
- Ninguna. R18, R19 y R31 de mc6845 son de la slice core-board2-03.

CHECK
`rows check --partial` y `rows check` sin `--partial`, exit 0 en mc146818, mc6845-device y mc6845.

DOCUMENTS
- Añadido: `MC6845.raw.txt`, datasheet de Motorola. El PDF trae capa de texto de OCR de Acrobat, así que va como `maker-datasheet`, texto `ocr`. El segundo URL es la copia de Wayback, idéntica byte a byte.
- Usado de la tabla: `MC146818A.raw.txt`.
- NEEDS-OCR: ninguno.

OLD ENTRY WRONG
- Los diccionarios viejos no se han copiado. Las líneas citadas contradicen esto:
  - mc146818 0x0E..0x3F: no es RAM llana en DOSBox-X. Ahí 0x10, 0x12, 0x19 a 0x2C y 0x39 a 0x3A salen de las imágenes de disco o de valores fijos, 0x32 y 0x37 salen del reloj, y las escrituras a 0x0F se enmascaran. Son notas `differs`.
  - mc6845 R12 a R17: el documento marca R12 y R13 como solo escritura y R16 y R17 como solo lectura.

QUESTIONS
- Una entrada de dispositivo con código de DOSBox-X debe un veredicto de DOSBox-X en cada fila, también en las tres de RESET, y DOSBox-X no tiene reset del 6845. `absent` exige un cuerpo entero de como mucho 12 líneas.
  - Quité DOSBox-X de `chip:device:mc6845`. Así el registro de dirección de DOSBox-X no queda cubierto ahí.
- El veredicto de DOSBox-X para "si se escribe cero en R3, no hay HS" es un `agrees` sobre un final de sync de ancho cero (`vga_draw.cpp` línea 7668). Es el más débil de la slice; probarlo exige el motor de dibujo.
- Dejé sin declarar las líneas 708 a 712 del datasheet del mc146818: repiten lo que ya cubren los registros A y B.

CALLEES
- Seis añadidos, ninguno cambiado: `dosbox-x:VGA_StartResize` y `mame:cclks_to_attotime` (engine); `mame:m_out_de_cb`, `mame:m_out_hsync_cb` y `mame:m_out_vsync_cb` (writes); `mame:enabled` (none:accessor).

Audit
- Hice tres auditorías de solo lectura en vez de una, repartidas por tamaño, y verifiqué cada hallazgo en el código fuente.
- Arreglé lo que se sostenía: seis `agrees` pasaron a notas `differs` y se corrigieron varias frases con una negación o una cautela perdidas. Descarté dos hallazgos que el código desmentía.
- `review-<diccionario>.txt`, `counts.md`, `times.tsv` y las salidas de `check` están en la carpeta de la slice.