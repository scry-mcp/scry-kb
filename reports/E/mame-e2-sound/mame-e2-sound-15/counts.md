# ymf278b, slice mame-e2-sound-15

## Entries

Written: 17 of 17 listed in `entries.tsv`. One dictionary file,
`pkg/knowledge_rows/ymf278b.json`, `source: emulator`.

| Key | Name |
|---|---|
| 0x02 | system control |
| 0x03 | memory address high |
| 0x04 | memory address mid |
| 0x05 | memory address low |
| 0x06 | memory data |
| 0xF8 | FM output mix |
| 0xF9 | PCM output mix |
| 0x08..0x1F | wave table number low |
| 0x20..0x37 | wave table number high |
| 0x38..0x4F | F-number high, octave |
| 0x50..0x67 | total level |
| 0x68..0x7F | key on, damp, panpot |
| 0x80..0x97 | LFO speed and vibrato |
| 0x98..0xAF | attack and decay rate |
| 0xB0..0xC7 | sustain level and rate |
| 0xC8..0xDF | rate correction, release |
| 0xE0..0xF7 | AM depth |

Not written: none. No key is covered by another entry, so there is no `merged.tsv`.

## Rows

80 rows, 90 quotes, 89 regions over the MAME tree. Every row is a note of
`mame`; there is no `doc` row and no verdict, since the dictionary has no official
document.

| Subject `on` | Rows |
|---|---|
| is | 52 |
| write | 20 |
| order | 4 |
| read | 2 |
| reset | 2 |

| `vs` | Rows |
|---|---|
| extra | 80 |

Verdicts by class: none (an `emulator` dictionary owes none).

## Callees

None added or changed. Every region is a `lines` span in a pinned MAME file, so
`rows cover` lists no `call` item; no callee decision is owed.

## Documents

- Found: a Yamaha YMF278B catalog (LSI-4MF2782, 1993.12) captured at
  `~/.local/state/scry/documents/YMF278B.raw.txt` (20 pages, OCR by OCRmyPDF
  17.14.2 and pdftotext -raw 26.10.0). Its register grid is damaged by the OCR:
  addresses read `OOH~01H`, `O6H`, `O8H~1FH`, `BOH~C7H` and `FQH`, bit columns are
  rejoined (`2 | 1 | 0 register`, `$2 | S1 Sie)`, `f9 | 8 {7`), and the
  `E0H~F7H` row is missing from the table. It is therefore not quotable line for
  line and the dictionary is `source: emulator`.
- Not added to any document table, and not added to `unreadable.txt` (a file
  outside this slice). The capture was already on disk when the slice opened; its
  download URL is not recorded anywhere in the state.
- A second, Japanese scan of the same catalog exists on archive.org
  (`yamaha-chip-jpn/YMF278B.pdf`, 20 pages, Japanese text).
- The 71-page English "OPL4 YMF278B Application Manual" at
  `http://www.msxarchive.nl/pub/msx/docs/datasheets/opl4.pdf` was downloaded and
  checked: it has no text layer, so it cannot be captured here.
- NEEDS-OCR: none written; the coordinator's mandate already records the chip as
  OCR-damaged.

## Old entry wrong

There is no old `ymf278b` dictionary in the lane, so nothing to contradict.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `rows review`. Three
findings, all verified by reading the cited lines, all fixed:

1. 0x03 row 3 said the auto-increment writes the six low bits into 0x03; line
   216 writes bits 16-21.
2. 0x08..0x1F row 5 said "above 384" and ignored the nonzero-header condition;
   line 404 is `>= 384` and line 407 tests the header.
3. 0x68..0x7F row 3 omitted that the attack or release starts only when the
   key-on bit changes (line 242).

Met and fixed in the same pass: the dictionary never said that PCM data writes
are ignored until the FM register file's NEW2 flag is set (ymfm_opl.cpp 1831).
One row on the 0x02 entry now states it.

## Check

- `rows check --partial`: exit 0 (17 entries, 283 items, 0 open, 0 faults).
- `rows check` without `--partial`: exit 0.
