All checks are green and the audit's findings are resolved. Closing report:

---

**SLICE**: `dx-g10-vga_xga-07` — dictionary `vga_xga` (S3 enhanced-mode registers, emulator dosbox-x), 14 listed keys: the odd-byte ports 86E9H, 8EE9H, 92E9H, 96E9H, A6E9H, AAE9H, AEE9H, B2E9H, BAE9H, BEE9H; the short-stroke pair 9EE8H and 9EE9H; and E2EAH and E2E0H.

**WRITTEN**: 14 entries, 14 keys: `vga_xga:register:0x86E9`, `0x8EE9`, `0x92E9`, `0x96E9`, `0x9EE8`, `0x9EE9`, `0xA6E9`, `0xAAE9`, `0xAEE9`, `0xB2E9`, `0xBEE9`, `0xBAE9`, `0xE2EA`, `0xE2E0`. No `merged.tsv`: every listed key has its own entry.

**NOT WRITTEN**: none.

**CHECK**: `rows check --partial vga_xga.json` → exit 0 (119 entries, 4405 items, open 0, faults 0). The file stays in the tool's `indent=1` form.

**DOCUMENTS**: Found — the three S3 captures already in the lane's table (Trio32/Trio64 DB014-B, Trio64V+ DB018-A, ViRGE DB019-B), used as the official source. Added — none. NEEDS-OCR — none. E2E0H appears in none of them nor in the 86C928 book already in `documents/`; that entry is `source: emulator`, with `searched` naming the source header (cites no document), the maker's site (403), bitsavers, archive.org and an index.

**OLD ENTRY WRONG**: (1) 0x9EE8/0x9EE9 — "falls to S3D_Write" reads as if S3D handles them; the ViRGE branch does call `S3D_Write`, but it accepts only the B000/B400 blocks, so the write is only logged and nothing is stored. (2) 0xE2E0/0xE2EA — "image transfer data" is true only on a ViRGE; on a Trio64/Trio64V+ the write is only logged. (3) 0xBEE9 — the index in bits 15-12 is the *write* index; the read index is bits 2-0 of BEE8H, Index 0FH (my first draft had this backwards and the audit caught it).

**QUESTIONS**: no rule of the check that I believe wrong. Two tool observations, neither blocking: a row that trips a rule at parse time (for example over 30 words) is dropped from the entry, and the lines it quoted then surface as `OPEN` faults without saying why — the two symptoms are not linked in the output; and `knowledge.seal` demands `indent=2` while `knowledge.rows` writes dictionaries with `indent=1`, so only the harness's `rows seal` path can seal them.

**CALLEES**: none added, none changed.

The read-only audit returned six findings; I verified each against the captures and the DOSBox-X source. Three were real errors (the BEE9 index direction, the B2E9 register width, the BAE9 "differs" for bits the document leaves undefined), one was a missing quote (0x9EE9 now quotes the manual's own low-byte/high-byte statement), and one a shape correction: the datasheet never states a byte address at xxE9H, so the doc rows now state the register and its bits 15-8, and the odd-port address lives only in the emulator notes, anchored on the `IO_RegisterWriteHandler` line. Artifacts in the slice folder: `review-vga_xga.txt`, `check-vga_xga.txt`, `counts.md`, `times.tsv`, plus `vga_xga.before.json` (the dictionary as I found it).