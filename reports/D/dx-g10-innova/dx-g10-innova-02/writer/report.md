La auditoría ya terminó y está aplicada; este aviso era el temporizador que dejé antes de que llegara su informe. No queda trabajo pendiente y lo he vuelto a comprobar ahora mismo:

- `review-innova.txt` es posterior a las correcciones (17:27) y contiene las frases ya arregladas (fila 2 de 0x1C con los dos destinos, fila 8 y fila 3 de 0x1D..0x1F acotadas a lo que muestran sus líneas).
- `counts.md`, `merged.tsv` y `times.tsv` están escritos; el informe de cierre ya se entregó con sus ocho apartados en el orden del mandato.
- `rows check` del diccionario `innova`: exit 0 completo y exit 0 con `--partial`.

Los tres hallazgos del auditor se verificaron leyendo el código: dos se corrigieron (la fila del phaser y la cita que se quedaba en `return output()`), y el tercero —la negación «no hay case de escritura»— se resolvió acotando las dos frases, porque el switch de escritura ocupa 79 líneas y no cabe en las 12 que admite una nota; esa limitación quedó anotada en QUESTIONS del informe.