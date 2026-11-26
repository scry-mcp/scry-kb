SLICE: mame-sup1-01 (lane mame-sup1), emulator mame. Los 22 entradas están escritas y los seis diccionarios cierran. Faltan dos cosas que no controlo: NEEDS-OCR del 8255A y un par de cierres que dependen de otros slices (véase `QUESTIONS`).

WRITTEN: 22 de 22.
- i8255-device (1): `chip:device:i8255`
- i8255 (8): `i8255:register:0x00` leer/escribir, `0x01` leer/escribir, `0x02` leer/escribir, `0x03` leer/escribir
- i8255-commands (2): `0x80..0xFF`, `0x00..0x7F`
- i8251-device (1): `chip:device:i8251`
- i8251 (4): `i8251:register:0x00` leer/escribir, `0x01` leer/escribir
- i8251-commands (6): `0x00..0x1F`, `0x20..0x3F`, `0x40..0x5F`, `0x60..0x7F`, `0x80..0x9F`, `0xA0..0xBF`

NOT WRITTEN: ninguno.

CHECK (`rows check`, exit code por diccionario; los tres 8251 ya se comprobaron sin `--partial` y también salen en 0):
- i8255-device: `--partial` 0, completo 0
- i8255: `--partial` 0, completo 0
- i8255-commands: `--partial` 0, completo 0
- i8251-device: `--partial` 0, completo 0
- i8251: `--partial` 0, completo 0
- i8251-commands: `--partial` 0, completo 0

Auditoría (`opt-postwork-auditor`, sonnet): 19 hallazgos. Leí cada uno contra el código y todos se sostenían, así que los corregí:
- Un `agrees` pasó a `differs` donde el código contradice la fila: la escritura del puerto C en modo 1 maneja los pines que no son de handshake; también el mode set del 8255 con las opciones de la variante.
- Frases recortadas a lo que muestran sus líneas.
- Filas partidas en dos.
- Una región nueva (`write_dsr`) para sostener la fila de DSR.
Tras las correcciones volví a pasar `check` y regeneré los `review`.

DOCUMENTS:
- Encontrados y añadidos a la tabla del carril (`knowledge_index/datasheets.json`):
  - `8251A.raw.txt`: Intel 8251A, orden 205222-002, con capa de texto; copia archivada en web.archive.org.
  - `82C55A.raw.txt`: Intel 82C55A CHMOS, orden 231256-004, con capa de texto; copia archivada en web.archive.org.
- NEEDS-OCR 8255A https://mark-ogden.uk/files/intel/publications/231308-003%208255_8255A-5%20Programmable%20Peripheral%20Interface-Aug91.pdf (escaneo sin texto). Usé el 82C55A como documento del 8255, así que ese diccionario describe la variante CMOS. La lectura de la palabra de control en el 82C55A no existe en el 8255A, y MAME la devuelve; el documento 8255A cambiaría esa fila.
- El 8251 de 1993 (`205222-003`) tampoco tiene capa de texto; no lo necesité.

OLD ENTRY WRONG: no comparé nada con los diccionarios viejos porque no los usé como fuente, así que no hay desacuerdos que anotar.

QUESTIONS:
- Una fila `absent` sobre el cuerpo entero de `device_reset` del 8251 (36 líneas) no cabe en el límite de 12 líneas por cita. Bloquea la fila "SYNDET/BRKDET se pone en salida baja con RESET" (líneas 452-455), que dejé como `is` sin veredicto. La regla de 12 líneas parece demasiado estricta para ese caso.
- `rows check` solo deja `unfollowed` si la llamada es `shared:<entrada>`, no si es `open`. Por eso `mode_w` y `command_w` son `shared:` y no `open`.
- Las líneas de las figuras de formato (modo y estado del 8251A) salen de `pdftotext` como listas planas de etiquetas. Dos filas llevan la salvedad en su texto ("figure order of the capture"). Las de PE y FE del estado y el formato de bits de la figura 6 del 82C55A (en imagen) no están cubiertas.
- Las celdas de `i8251-commands` se reparten por los bits 7-5 (EH, IR, RTS) y cada celda necesita líneas propias del documento. Las celdas `0x60..0x7F` y `0xA0..0xBF` quedaron con una o dos líneas y filas casi duplicadas; el slice 02 añade `0xC0..0xFF` y debe cerrar las líneas compartidas con `parent` o `elsewhere` hacia mis entradas, que ya poseen todas las líneas del rango declarado.

CALLEES:
- Añadí en `callees.json` (todos con prefijo `mame:`):
  - `none:accessor`/`log`/`macro`/`libc`: `group_mode`, `port_mode`, `port_c_upper_mode`, `port_c_lower_mode`, `side_effects_disabled`, `LOG`, `LOGSTAT`, `LOGCOM`, `LOGMODE`, `LOGBITS`, `BIT`, `printf`.
  - `engine` (también en la cabecera `engine` de cada diccionario): los nueve callbacks `m_in_*`/`m_out_*`/`m_tri_*` del 8255, `update_rx_ready`, `update_tx_ready`, `transmit_register_setup`, `transmit_register_reset`, `receive_register_reset`, `set_data_frame`, `m_rxrdy_handler`, `m_txrdy_handler`, `m_txempty_handler`, `m_syndet_handler`.
  - `writes`: `m_txd_handler`, `m_rts_handler`, `m_dtr_handler`.
  - `open`: todos los `read_mode*`/`write_mode*`, `read_pc`, `output_pc`, `set_mode`, `set_pc_bit`, `set_ibf`, `set_obf`, `set_inte`, `set_inte1`, `set_inte2`, `set_intr`, `check_interrupt`, `data_r`, `status_r`, `data_w`, `control_w`, `sync1_w`, `sync2_w`, `update_syndet`, `check_for_tx_start`, `start_tx`, `is_tx_enabled`, `update_tx_empty`.
  - `shared:`: `mode_w` → `chip:device:i8251`, `command_w` → `i8251:command:0x00..0x1F`.
- No cambié ninguna decisión que ya existía de otros carriles. Sí cambié algunas mías mientras escribía:
  - `output_pc`, `set_ibf`, `set_obf`, `set_inte`, `set_inte1`, `set_inte2`, `set_intr`, `check_interrupt`, `set_mode`, `set_pc_bit` empezaron como `shared:` y acabaron en `open`.
  - `mode_w` y `command_w` hicieron el camino contrario: de `open` a `shared:`.

Archivos en `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup1/mame-sup1-01/`: `review-<dictionary>.txt` (seis), `counts.md` y `times.tsv`. Los seis diccionarios están en `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-sup1/pkg/knowledge_rows/`.

Sin comprobar: el servidor MCP de MAME no lo toqué (no hizo falta), y no compré ningún emulador en vivo; todas las verdades salen de lectura de código y de la herramienta frozen.