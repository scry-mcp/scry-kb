SLICE: mame-vid-03 (lane mame-vid)

FIXED: 0

KEPT: 1. The reader's only line is `INVALID - - unreadable`: no dictionary exists and zero rows were examined. It is not a verdict on any row, so there was nothing to fix. The line that shows it is `find` over `pkg/knowledge_rows`, which holds only the `sega315_5124` files and `callees.json`, with no `*sega315_5313*` file. The writer's `counts.md` says 0 of 41 entries were written, because the Genesis Software Manual scan has no usable text layer (`NEEDS-OCR`).

CHECK: `rows check --partial` exits 3 for each dictionary of the slice, with `No such file or directory`. This is not a failure of a correction. The mandate asks for exit 0, which cannot happen until the entries exist.
- sega315_5313-regs: 3
- sega315_5313-commands: 3
- sega315_5313-device: 3
- sega315_5313: 3

Files left:
- `corrector/corrections.tsv` holds the single `kept` line above.
- The four `review-*.txt` files in the slice folder are unchanged. They cannot be regenerated, since `rows review` has no dictionary to read, and they still say `No dictionary written: NEEDS-OCR`.

ALSO CHANGED: nothing.

QUESTIONS: The slice needs a readable text capture of the Genesis Software Manual (https://archive.org/details/sega-genesis-software-manual), kept in `~/.local/state/scry/documents/` with its row added to the document table. Someone has to supply that capture, then a writer can write the 41 entries and the reader and corrector can run again. I did not write the entries myself, because there are no official lines to quote.