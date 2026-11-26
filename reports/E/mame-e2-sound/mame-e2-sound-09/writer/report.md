## Cierre del slice

Limpieza hecha: eliminé el `probe/` con la copia a medias del diccionario. La carpeta del slice queda con `merged.tsv`, `review-es5505.txt`, `counts.md`, `times.tsv` y `build.py` (el generador que conserva las filas en forma legible).

**SLICE** mame-e2-sound-09, dictionary `es5505`, 45 listed `register` keys.

**WRITTEN** 6 entries covering all 45 listed keys through `merged.tsv`: `es5505:register:0x00..0x01:write`, `0x02..0x03`, `0x04..0x05`, `0x06..0x07`, `0x08..0x0C`, `0x0D..0x0F` (98 rows: 86 `doc`, 12 `mame`; 35 `agrees` closures, 5 `absent`, 6 `extra`, 1 `differs`). The listed keys were folded because the chip has sixteen register addresses whose meaning the page register selects: a `register` key cannot be `low:0x00`, and the three page blocks collide on the same address, so each entry is a ranged key and `merged.tsv` maps every listed key to its covering entry.

**NOT WRITTEN** none.

**CHECK** `es5505`: exit 0 for `rows check --partial` and exit 0 for `rows check` (TOTAL entries 6, items 561, open 0, faults 0; official lines 220, owned by an entry 220, unowned 0). `slice_complete.py`: "all entries written".

**DOCUMENTS** `ES5505.raw.txt` (Ensoniq OTIS specification, class `maker-datasheet`, text `ocr`) was already in the lane's document table and in `~/.local/state/scry/documents/` when the slice started; I added nothing and no capture was made. Its two table URLs are the same Google Drive file, so the table has no archive copy; that is the table's to settle, not mine. No NEEDS-OCR.

**OLD ENTRY WRONG** (1) The listed keys `low:0x00`, `high:0x0f`, `test:0x08` are not canonical `register` keys (`keys.canonical` wants `0x` hex or a range), and as plain addresses the low, high and test blocks collide on the same key with the same `access`. (2) `high:0x00` is listed as CR, and MAME indeed stores it as the control register, but the document's register map for pages 32-63 does not list register 0; the entry records that as a MAME `extra` note, not as the document's. (3) The old name `test:0x09 PAR` and `test:0x08 SERMODE` hold; `low:0x0c unused` holds only as MAME's reading, the document says nothing about register 0x0C.

**QUESTIONS** The rule I believe is a poor fit: `REQUIRED["register"]` demands a `doc` row on `read` or `write` in **every** entry, but this specification states access generically once ("All bits in all the voice specific registers can be written to and read from", line 147-148) and a line belongs to one entry. That is what forced ranged entries over the address space instead of one entry per register; the row it blocks is a single-register entry such as `0x02` (loop start high), whose own passage never mentions writing. The underlying gap is that `scry-knowledge/2` has no way to say a register address is banked by a page register.

**CALLEES** added, none changed: `mame:m_sample_rate_changed_cb` engine, `mame:update_internal_irq_state` engine, `mame:update_irq_state` engine, `mame:m_irq_cb` engine, `mame:get_address_acc_shifted_val` none:accessor, `mame:get_address_acc_res` none:accessor, `mame:get_integer_addr` none:accessor.

El auditor de solo lectura dio 13 hallazgos; los verifiqué leyendo las líneas: doce se sostenían y están corregidos (cotas de cita que cortaban la frase, la posición por bit de SERMODE que la línea no fija, la lectura de PAR sin la guarda del callback, la negación de 0x0C que no cubría el bloque de canales, y la cita del verificador de IRQV), y el restante ya estaba corregido antes de que se renderizara el texto que auditó.