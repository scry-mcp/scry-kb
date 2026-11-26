Terminé. Informe final:

**SLICE**
mame-snd2-01 (lane mame-snd2): `ymopm-device` y `ym2151` (YM2151 OPM).

**WRITTEN**
22 de 22: `chip:device:ym2151` y las 21 `ym2151:register:*` (0x01, 0x08, 0x0F, 0x10, 0x11, 0x12, 0x14, 0x18, 0x19, 0x1A, 0x1B y los diez rangos 0x20..0x27 a 0xE0..0xFF).

**NOT WRITTEN**
Ninguna.

**CHECK**
- `ymopm-device`: `check --partial` rc=0 y `check` sin `--partial` rc=0.
- `ym2151`: `check --partial` rc=0 y `check` sin `--partial` rc=0.

Audit (`opt-postwork-auditor`, sonnet), 28 hallazgos, verificados uno a uno:
- **Corregidos (hallazgos 3, 4, 5, 7, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21, 23, 24, 25):**
  - Se partieron filas.
  - Se recortaron frases que decían más que sus líneas.
  - Se añadieron las líneas de `case` y de cuerpo que faltaban en los `agrees`.
  - Se añadieron las constantes `OPERATORS`, `CHANNELS` y `DEFAULT_PRESCALE` a los `agrees` de timer A y timer B.
  - Se añadió el cuerpo de `update_timer` al `agrees` de LOAD.
  - Se añadió la rama del ruido en `ymfm_fm.ipp` al `agrees` de NE.
  - Se añadió `fm_channel::keyonoff` al `agrees` de KON.
- **No son defecto (hallazgos 1, 2, 8, 9, 10):** `rows review` corta las líneas largas en pantalla, pero la línea del capture está entera (82-83, 86, 88) y lleva el texto que la frase afirma.
- **No cambiados (hallazgos 6, 18, 22, 26, 27, 28):** son filas de propósito de un bit o de una guarda de 3 líneas. La regla del contrato las cierra en el store o en la lectura del bit. El auditor las marcó como borde.

**DOCUMENTS**
- Encontrado y añadido: manual de aplicación del YM2151 de Yamaha (archive.org, `maker-guide`, capa de texto OCR). Está como `YM2151.raw.txt` en la tabla del lane, con el PDF y la captura en `~/.local/state/scry/documents/`.
- Leí también el catálogo de bitsavers (`YM2151_199112.pdf`). No lo añadí porque el manual trae el mismo texto de pines.
- NEEDS-OCR: ninguno.
- Límite del documento: los mapas de direcciones y los diagramas de bits salen ilegibles en el OCR. Las direcciones de cada registro vienen del código de MAME, y las filas se apoyan solo en la prosa del manual.

**OLD ENTRY WRONG**
No encontré contradicciones con las líneas. Dos diferencias menores:
- Según el diccionario antiguo, el registro 0x1B es "CT, LFO waveform", y el manual lo confirma por el texto de CT y de la forma de onda.
- El antiguo trata 0x1A como un registro propio. El manual no lo menciona: PMD y AMD comparten un solo dato. Por eso es una entrada `source: emulator`, con `searched` rellenado. En `searched`, el lugar `index` consta como "no consultado" y `maker` solo por una búsqueda web.

**QUESTIONS**
1. `rows review` imprime las líneas largas del capture cortadas. Un lector que juzga solo por esa salida ve frases "sin respaldo" que sí lo tienen (hallazgos 1, 2, 8, 9, 10).
2. `lines` regions en `ymfm_mame.h` y `ymfm_fm.ipp`: el lister no halla métodos `... override {` ni `fm_engine_base<T>::f`. Hay que usar rangos de líneas, que listan también los comentarios como ítems.

**CALLEES**
Añadidas 19 decisiones, ninguna cambiada:
- Con clave de fichero:
  - `ymopm.cpp write` → engine
  - `ymfm_opm.cpp write` → writes
  - `ymfm_opm.cpp status` → engine
- Con clave de nombre:
  - `intf` y `clock_prescale` → none:accessor
  - `ymfm_is_busy` y `compute_noise_volume` → engine
  - `ymfm_set_busy_end`, `ymfm_external_write`, `m_update_irq`, `m_io_write`, `keyonoff`, `set_reset_status`, `update_timer` y `ymfm_set_timer` → writes
  - `read_status`, `write_address` y `write_data` → open
  - `log_unexpected_read_write` → none:log

Ficheros en la carpeta de la slice (`/Users/marcos/.local/state/scry/kb-groups/lanes/mame-snd2/mame-snd2-01`): `review-ymopm-device.txt`, `review-ym2151.txt`, `counts.md` y `times.tsv`.