La rodaja ya está cerrada; este aviso llegó después de recoger el informe del auditor.

Resumen de lo hecho con la auditoría: siete hallazgos, verificados uno a uno leyendo sus líneas.

- Cuatro se sostenían y quedaron corregidos: la tabla del bloque en ESI de `AX=DE0Ch` decía que 04h y 08h guardaban los valores de GDTR e IDTR cuando guardan su dirección lineal; un `agrees` de `XMS 0Eh` citaba solo la máscara y ahora cita la llamada y la máscara; un `agrees` de `AX=DE01h` citaba un solo descriptor y ahora cita los tres; y una fila de `AX=DE0Bh` convertía una obligación del cliente en un hecho.
- Dos describían filas que yo ya había reescrito antes de que el auditor las leyera (el `in DX` de `AH=01h` y la fila de estado del chequeo de instalación); están comprobadas tal como quedaron.
- Una tercera (`XMS 0Ch`) quedó cubierta por la reescritura previa y su observación de fondo se mantuvo en la corrección.

Tras los arreglos, las dos comprobaciones vuelven a dar código de salida 0 (`int67` con 44 entradas y `xms` con 22), las revisiones y los recuentos están regenerados en la carpeta de la rodaja, y `times.tsv` queda cerrado.