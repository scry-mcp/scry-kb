La rebanada dx-svc1-03 está cerrada. La auditoría terminó tiempo atrás, sus nueve hallazgos quedaron verificados (ocho se sostenían y están corregidos; el noveno no, la línea 3352 sí estaba cerrada), y el estado en disco lo confirma: `int31` y `int2f` pasan `rows check --partial` con código de salida 0, cero elementos abiertos y cero faltas.

Lo entregado en el cierre anterior sigue en pie:

- **Escrito**: 27 entradas nuevas (26 de `int31`, el diccionario DPMI completo de la rebanada, y `0x2F/0x15/0x10` en `int2f`), más la entrada `0x2F/0x15/0x0F` de una rebanada anterior llevada a las reglas.
- **No escrito**: ninguna.
- **Documentos**: solo la lista de Ralf Brown, ya en la tabla; nada que añadir ni capturar con OCR.
- **Callees**: tres decisiones nuevas, ninguna cambiada.
- **Ficheros de la rebanada**: `review-int31.txt`, `review-int2f.txt`, `counts.md` y `times.tsv`, todos presentes.

El informe final completo, con los códigos de salida citados y las dos preguntas sobre reglas del chequeo (la fila `out` obligatoria para las llamadas con retorno `???`, y la línea que no puede ser a la vez reclamada por una fila y cerrada como `key`), es el que envié en el turno anterior.