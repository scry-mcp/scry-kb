Mi tarea terminó: los veredictos de la rebanada están escritos en `reader.tsv` y los tiempos en `times.tsv`, y el informe de cierre va en el mensaje anterior.

Lo que queda es un proceso ajeno a esta sesión: PID 89587, en marcha desde hace unos cuatro minutos, un DOSBox-X lanzado con la conf de `demos/bricks/bricks.conf` (con `-time-limit 1800 -break-start`). No lo he arrancado yo y no lo he tocado.

¿Lo mato, o lo conservo? Si lo conservo, se registra con `python3 ~/.claude/hooks/process-check.py --accept 89587` y deja de salir en el aviso. Mi recomendación es matarlo si no hay nadie mirándolo: está parado en el arranque del depurador y lleva un límite de media hora, así que no va a terminar solo en breve.