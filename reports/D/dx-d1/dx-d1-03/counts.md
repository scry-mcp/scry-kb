# dx-d1-03, the `keys` dictionary

## Entries

- Written: 28 of 28 listed. `keys:input:0`, `1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`,
  `a`, `b`, `backslash`, `backspace`, `c`, `capslock`, `comma`, `d`, `delete`, `down`, `e`,
  `end`, `enter`, `equals`, `esc`, `escape`, `f`, `f1`.
- Not written: none. No key merged into a range: an `input` key is text and takes no range.

## Rows, by party

| Party | Rows | Subjects |
|---|---|---|
| `doc` (Ralf Brown's list) | 56 | 28 `is`, 28 `value 0x..` |
| `dosbox-x` | 28 | 28 `place` |
| `mame` | 0 | the dictionary declares dosbox-x only |

## Verdicts, by class

| Class | Count |
|---|---|
| `agrees` | 28 |
| `differs` | 0 |
| `absent` | 0 |
| `unfollowed` | 0 |

The three extended keys (`delete`, `down`, `end`) carry no extra verdict: their `place` note
states that the case sets `extend` and that the tail sends E0h before the make code, quoting
both lines, so the prefix is proved there and the `value` row keeps only the make code, which
is what the list's table says of the key. The audit of the rows found the first wording of those
three rows claiming the prefix for the key on lines that do not carry it, and it was corrected.

Closures that are not verdicts: 28 `key` over the `switch (keytype)` line of the region, and
28 `structure` over the early `if (keyb.reset) return;`.

## Callees

- Added: none. The `place` note quotes the dispatcher's call lines and the case line; no callee
  is followed, so the callee table keeps the decisions it already had.

## Documents

- Found: Ralf Brown's list, release 61, already in the tool's sources: `INTERRUP.A`, Table 00006
  "Values for keyboard make/break (scan) code", lines 651-718. No download, no OCR.
- Missing: none. No datasheet is owed: an `input` entry's official source is the list's scan
  code table.
- Added to a document table: nothing (the list is not in a document table; it is the tool's own
  `rbil61` source).
