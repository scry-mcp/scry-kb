Esas coincidencias son texto del código fuente de MAME, no errores.

**SLICE** mame-snd1-01

Los siete diccionarios terminan en exit 0 con `rows check --partial`. Hoy los tres tipos de cierre son 0 en todos: los ítems `state` ya los había cerrado una pasada anterior, y volví a ejecutar el check antes de tocar nada.

| Dictionary | By a new row | By a note | By a closure | Exit |
|---|---|---|---|---|
| ay8910-device | 0 | 0 | 0 | 0 |
| ay8910 | 0 | 0 | 0 | 0 |
| okim6295-device | 0 | 0 | 0 | 0 |
| okim6295 | 0 | 0 | 0 | 0 |
| okim6295-commands | 0 | 0 | 2 (a `lookup` item, not `state`; see below) | 0 |
| msm5205-device | 0 | 0 | 0 | 0 |
| msm5205 | 0 | 0 | 0 | 0 |

- **Open `state` items today:** none in any of the seven dictionaries.
- **`okim6295-commands`:** it was at exit 1 with one open `lookup` item per entry. The item was `okim6295.cpp:59`, `s_volume_table[command & 0x0f]`.
  - **What I added:** a `parent` closure over lines 59-69 in each of the two entries (`0x00..0x7F` and `0x80..0xFF`). Its owner is `okim6295:register:0x00:write`. That entry already holds those lines in its row 107 (attenuation 0x09 to 0x0F gives volume 0).
  - **Why I did it:** the mandate requires exit 0. The addition is closure-only, and no row was changed.
  - **Check:** I ran it and got `open 0, faults 0`.
- **Regenerated:** all seven `check-<dictionary>.txt` and `review-<dictionary>.txt` in the slice folder. All exit 0.

**QUESTIONS**
- `okim6295-commands`, both entries: the tool owes a `lookup` item at `okim6295.cpp:59` (`s_volume_table[command & 0x0f]`) although the entries read nothing of that table in their own region. The read is at line 276 inside the `write` handler, which the `parent` closure over 236-293 already hands to `okim6295:register:0x00:write`. It looks like the same handoff should cover the table the read uses, without a second closure per entry. If so, the closure I added by hand was the work-around.

No commit, no test, no other model.