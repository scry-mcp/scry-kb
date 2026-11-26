El slice está cerrado. Resumen para ti antes del informe que pide el mandato:

Escribí las 8 entradas del controlador de atributos VGA (puertos 0x3C0 y 0x3C1, la paleta 0x00–0x0F como una entrada con rango, y los registros 0x10–0x14), apoyadas en la guía de IBM *PS/2 Hardware Interface Technical Reference — Video Subsystems* que encontré en bitsavers y añadí a la tabla de documentos. `rows check` da rc=0 (también con `--partial`). La auditoría de lectura encontró seis defectos reales —una fila que prometía más de lo que decían sus líneas, una nota que se comía la condición de pantalla habilitada, un `agrees` que no citaba ninguna escritura del registro de datos, una nota `extra` mal clasificada, el bloqueo de 3DA sin documentar y la mitad de 0x3C1 sin línea citada—; los verifiqué leyendo el código y la captura y los seis quedaron corregidos.

```
SLICE
dx-g8-vattr-01, lane dx-g8-vattr, dictionary vattr (the VGA attribute controller registers).
Emulator declared: dosbox-x. Dictionary file:
/Users/marcos/.local/state/scry/kb-groups/lanes/dx-g8-vattr/pkg/knowledge_rows/vattr.json

WRITTEN
8 entries (all 23 listed keys):
vattr:register:0x3C0 (address register)
vattr:register:0x3C1 (attribute read port)
vattr:register:0x00..0x0F (palette registers; the range holds the 16 listed keys)
vattr:register:0x10 (attribute mode control)
vattr:register:0x11 (overscan color)
vattr:register:0x12 (color plane enable)
vattr:register:0x13 (horizontal pel panning)
vattr:register:0x14 (color select)
42 doc rows, 19 dosbox-x notes; 32 agrees closures, 18 extra, 1 differs.

NOT WRITTEN
None.

CHECK
vattr: rows check --partial rc=0; rows check (whole) rc=0.
official: 127 declared lines, 127 owned by an entry, 0 unowned.
slice_complete.py: rc=0 ("all entries written").

DOCUMENTS
Found and added: IBM Personal System/2 Hardware Interface Technical Reference,
Video Subsystems, September 1992 (42G2193), from bitsavers.
  PDF: ~/.local/state/scry/documents/PS2-Video-Subsystems.pdf
  Capture: ~/.local/state/scry/documents/PS2-Video-Subsystems.raw.txt
  (pdftotext -raw 26.10.0; class maker-guide; text ocr: the layer carries OCR glyph
  errors such as 03CO for 03C0, SO-column for 80-column, Nole for Note; the two whose
  meaning could change are flagged in their rows)
  Row added to the package table:
  /Users/marcos/.local/state/scry/kb-groups/lanes/dx-g8-vattr/pkg/knowledge_index/datasheets.json
NEEDS-OCR: none. Missing: none.

OLD ENTRY WRONG
The old dictionary's path column in entries.tsv is empty, so there is no old entry to
contradict. The candidates.md pointers were verified line by line against
dosbox-x-presence and every one holds (ports 448-453; cases 239, 271, 328, 332, 353, 388;
reads 426-435).

QUESTIONS
One rule of the check reads as a tension, though nothing was left blocked by it: an
`agrees` marked `nothing` must cite one whole body, and a verdict may cite at most 12
lines. read_p3c1 is 26 lines, so "a read of 03C1 does not toggle the flip-flop" could not
close on the whole function; I split the doc row and closed the 03C1 half on a case body
(422-426) instead. A cap in bodies rather than in lines would fit that rule better.

CALLEES
Seven decisions added, none changed:
dosbox-x:attr none:macro
dosbox-x:VGA_ATTR_SetPalette writes
dosbox-x:VGA_SetBlinking engine
dosbox-x:VGA_DetermineMode engine
dosbox-x:VGA_ComplexityCheck_ODDEVEN engine
dosbox-x:VGA_StartResize engine
dosbox-x:VGA_SetupHandlers engine
```

Ficheros en la carpeta del slice: `review-vattr.txt` (salida de `rows review`), `counts.md`, `times.tsv`. No escribí `merged.tsv`: el rango 0x00..0x0F ya contiene cada clave listada, que es el caso en que el mandato no pide línea.