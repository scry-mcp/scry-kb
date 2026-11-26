`SLICE` core-board1-01 (core-board1 lane)

Los 52 ítems `state` abiertos están cerrados, y `rows check --partial` termina en 0 en las cinco diccionarios. No hice commit, test ni segundo modelo, y no escribí fuera de los diccionarios y `review-*.txt`.

Ninguno se cerró dándole veredicto a una fila existente (`agrees`), porque la herramienta no lo admite. Cierre por vía:
- **Nota nueva:** 8.
- **Cierre `parent` (otra entrada ya tiene el veredicto):** 28.
- **Cierre `unseen`:** 16.

| Diccionario | Fila nueva | Nota | Cierre | Exit code |
|---|---|---|---|---|
| pit8253-device | 0 | 4 | 4 | 0 |
| pit8253 | 0 | 2 | 20 | 0 |
| pic8259-device | 0 | 0 | 2 | 0 |
| pic8259 | 0 | 2 | 18 | 0 |
| pic8259-commands | sin ítems abiertos | 0 | 0 | 0 |

Las notas son todas `extra` salvo una `differs`:
- **MAME, `pit8253-device`:** `extra` sobre cómo `device_resolve_objects` y `set_clockin` fijan `m_clockin` (reloj configurado y su cambio en marcha).
- **DOSBox-X, `pit8253-device`:** `differs` (fila 10 del documento): `set_active_counter` guarda la cuenta recién cargada como valor de lectura mientras el contador está parado.
- **DOSBox-X, `pit8253`:** `extra` sobre `TIMER_BIOS_INIT_Configure`: cuenta 0x10000 y latch de lectura 0 en el contador 0, y salida alta en los tres contadores.
- **MAME y DOSBox-X, `pic8259`:** `extra` sobre el reset del registro de máscara: MAME lo deja en 0x00 y DOSBox-X en 0xFF.

Los cierres `parent` apuntan a la entrada cuya región ya contiene la escritura con veredicto (por ejemplo, la cuenta que decrementa `decrease_counter_value` o el ICW2 que escribe `m_base`). Los `unseen` cubren resets al mismo valor de arranque, `DEBUG_PICAck` (comando del depurador, no alcanzable por el invitado) y el setter `set_output`.

Se regeneraron los `review-<dictionary>.txt` de los cinco diccionarios (`rows review`, rc=0).

`QUESTIONS`
- **Veredicto sobre una línea de estado:** `rows check` rechaza un `agrees` sobre la línea que escribe el miembro: "its lines hold no effect, only state" (`cited.py`, constante `_EMPTY`). Por eso la primera viñeta del mandato ("dar a la fila su veredicto desde ese código") no se puede cumplir. Lo probé con `pic8259.cpp:344` sobre la fila 20 de `pic8259-device` y lo retiré. ¿Debería la herramienta aceptar `agrees` sobre una línea `state`?
- **Sin razón propia para "no muestra nada nuevo":** solo existe `unseen` (la documentación lo cita para "listado del depurador"). Usé `unseen` con motivo para los resets al valor de arranque.
- **Ítems de `m_isr`/`m_irr` en `pic8259_device::write`:** `pic8259:register:0x00:read` entrega `m_irr` y `m_isr`, pero la herramienta no pide ítems por sus escrituras en `write` (ICW1 y EOI), mientras que sí los pidió para `m_imr` en `0x01:read`. No investigué por qué.