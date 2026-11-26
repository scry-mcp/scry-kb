# vga_paradise: what this slice wrote

Slice `dx-g10-vga_paradise-01`, lane `dx-g10-vga_paradise`, dictionary `vga_paradise`
(9 entries listed, 9 written), emulator DOSBox-X.

## Entries

Written: `vga_paradise:register:0x3CE`, `0x3CF`, `0x09`, `0x0A`, `0x0B`, `0x0C`, `0x0D`,
`0x0E`, `0x0F` (9 of 9).

Not written: none.

## Rows

| party | rows |
|---|---|
| doc | 65 |
| dosbox-x | 53 |

Quotes: 148. Closures that carry a verdict: 25 `agrees`; other closures: 24 `layout` (the
document's page headers, footers, figure labels and table cells), 28 `structure` (the
handler's lock guard and dispatch), 2 `parent` (two lines of the shared bank setup, owned by
the PR0A entry).

## Verdicts on the document's rows

Of the 65 `doc` rows, 16 are closed `agrees`, 41 carry a `differs` or `absent` note, and 8
owe no verdict: they are `is` rows the code has nothing to say about (the port's summary
line, the register table's two halves, the notation, the memory map, the four-plane
organisation, and the purpose bits of PR0A).

Notes by class: `absent` 29, `differs` 12, `extra` 7, `place` 5.

## Callees added to the table beside the dictionary

| callee | decision | why |
|---|---|---|
| `dosbox-x:bank_setup_pvga1a` | open | the bank setup lives in this file and the PR0A entry holds its body |
| `dosbox-x:VGA_SetupHandlers` | engine | the VGA engine reprograms the memory handlers |
| `dosbox-x:VGA_SetClock` | engine | the engine's clock table |
| `dosbox-x:gfx` | none:macro | `gfx(x)` is a struct-member macro, not a call |

No decision already in the table was changed.

## Documents

Found: the Western Digital 1991 data book section 19, "PVGA1A Video Graphics Array Device",
`19_PVGA1A.pdf`, at bitsavers' mirror
`http://bitsavers.trailing-edge.com/components/westernDigital/_dataBooks/1991_SystemLogic_Imaging_Storage/19_PVGA1A.pdf`
(the same file's `bitsavers.org` path answers 404). The archive copy recorded is the Wayback
snapshot of that URL.

Added: `PVGA1A.pdf` and `PVGA1A.raw.txt` in `~/.local/state/scry/documents/`, and the
document's row in `../pkg/knowledge_index/datasheets.json` (class `maker-datasheet`, text
`ocr`: the PDF carries Adobe Paper Capture's OCR layer, captured with `pdftotext -raw`
26.10.0).

The document's declared programming model is 423 lines of the capture: the VGA register
summary's two 03CE/03CF lines, the graphics index register, and the Paradise register section
(8.0 to 8.6) without the mangled DRAM addressing tables of 8.2, whose cells the capture
scrambles too far to quote.

NEEDS-OCR: none. The capture's text layer reads its register descriptions; the garbled parts
(bit rulers, table cells, letter O for digit 0) are closed as layout or named in the row that
quotes them.
