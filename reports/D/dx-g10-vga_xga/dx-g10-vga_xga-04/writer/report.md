He terminado el slice: las 28 claves están cubiertas (17 entradas propias y 11 fusionadas), `rows check --partial` sale en 0 y el auditor leyó las filas como las leerá un lector que no las escribió. Encontró dos frases que decían más que sus líneas (la de LXEND0_END1 daba por general el caso de la línea ascendente, y la de SRC_FG_CLR perdía el límite de 8/16 bits) y tres veredictos que citaban solo el despacho al motor; comprobé los cinco contra el captura y el código, los corregí, y la comprobación volvió a salir en 0. El informe del mandato, en su formato:

```
SLICE
vga_xga, dx-g10-vga_xga-04

WRITTEN
17 entries: vga_xga:register:0xA4F4 (PAT_FG_CLR, with 0xA8F4 and 0xACF4 merged),
0xA4F8 (SRC_BG_CLR), 0xA4FC (SRC_FG_CLR), 0xA500 (CMD_SET, with 0xA900 and
0xAD00 merged), 0xA504 (RWIDTH_HEIGHT, with 0xA904 and 0xAD04 merged),
0xA508 (RSRC_XY, with 0xA908 and 0xAD08 merged), 0xA50C (RDEST_XY, with
0xA90C and 0xAD0C merged), 0xA96C (LXEND0_END1), 0xA970 (LdX),
0xA974 (LXSTART), 0xA978 (LYSTART), 0xA97C (LYCNT), 0xAD68 (PRDX),
0xAD6C (PRXSTART), 0xAD70 (PLDX), 0xAD74 (PLXSTART), 0xAD78 (PYSTART).
All 28 listed keys are covered: the 11 merged ones are in merged.tsv.

NOT WRITTEN
None.

CHECK
vga_xga: rows check --partial exit code 0 (items 1397, open 0, faults 0).

DOCUMENTS
The S3 ViRGE capture (S3-ViRGE.raw.txt) was already in the document table and
in ~/.local/state/scry/documents/; nothing downloaded, nothing added, no NEEDS-OCR.

OLD ENTRY WRONG
No old entry's text contradicts the lines (entries.tsv carries names, not prose).
Two places where the old list's shape does not match the document: the list gives
0xA904/0xAD04, 0xA908/0xAD08 and 0xA90C/0xAD0C as separate keys, while the ViRGE
datasheet documents RWIDTH_HEIGHT, RSRC_XY and RDEST_XY once, at the BitBLT address
only; they are written as one entry each, and the emulator's acceptance of the line
and polygon addresses is an extra note. 0xACF0 is already described in the earlier
entry 0xA4F0, so it is recorded as merged, not written twice.

QUESTIONS
None.

CALLEES
Added 21: bitblt_validate_port, line2d_validate_port, poly2d_validate_port as
none:accessor; set__mono_pat_fgcolor, set__src_bgcolor, set__src_fgcolor,
set__rect_width_height_0104, set__rect_src_xy_0108, set__rect_dst_xy_010c,
set__lindrawend_016c, set__lindrawxdelta_0170, set__lindrawstartx_0174,
set__lindrawstartx_0178, set__lindrawcounty_017c, set__command_set as writes;
XGA_ViRGE_BitBlt_Execute, XGA_ViRGE_BitBlt_Execute_deferred,
XGA_ViRGE_Line2D_Execute, XGA_ViRGE_Line2D_Execute_deferred,
XGA_ViRGE_Poly2D_Execute, XGA_ViRGE_Poly2D_Execute_deferred as engine (also
added to the dictionary header's engine list). None changed.
```

Dos defectos encontrados en el emulador quedan como notas `differs` en las filas: DOSBox-X guarda los cinco bits de signo que el documento exige a cero en LXEND0_END1, y acepta LYSTART y LYCNT con bits 13-11 que el documento reserva; además, una escritura de rectángulo con el bit 9 (transparente) activo dibuja solo el color de primer plano aunque el bit 7 no esté puesto, contra la nota del documento. En el fichero del slice están también `counts.md`, `merged.tsv`, `review-vga_xga.txt` y `times.tsv`.