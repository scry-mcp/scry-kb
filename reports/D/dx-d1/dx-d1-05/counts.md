# dx-d1-05: keys, pageup to z, and the three mouse buttons

Written 2026-11-24. Source of the figures: the lane's `keys.json` as this slice left it
(`rows check --partial` exit 0; 80 entries, 374 items, 0 open, 0 faults) and `rows review` of
the 24 entries.

## Entries

- Written: 24, the whole list of `entries.tsv`.
  pageup, period, q, quote, r, return, right, rightbracket, s, semicolon, slash, space, t,
  tab, u, up, v, w, x, y, z, mouse-left, mouse-right, mouse-middle.
- Not written: none.
- Ranged keys and `merged.tsv`: none. Each of these keys has its own line of the list's make
  code table, so no entry covers several listed keys.

## Rows

| Party | Rows |
|---|---|
| doc | 42 (an `is` and a `value` row for each of the 21 keyboard keys) |
| dosbox-x | 30 (a `place` note for each of the 21 keys; two `is` notes and one `place` note for each of the 3 mouse buttons) |

Total 72 rows.

## Verdicts

| Class | Count |
|---|---|
| agrees (on each keyboard key's `value` row) | 21 |
| differs | 0 |
| absent | 0 |
| unfollowed | 0 |
| note `place` | 24 |
| note `extra` | 6 |

Closures: 21 `key` (the `switch (keytype)` of `KEYBOARD_AddKey1`) and 21 `structure` (the
`keyb.reset` guard of that function). The mouse entries have no closure: every line of their
regions is quoted by a row.

## Documents

- Used: Ralf Brown's list, `INTERRUP.A` table 00006 (the make code table), for the 21 keyboard
  keys. Already captured; nothing downloaded.
- Found or added: none.
- NEEDS-OCR: none.
- The three mouse buttons are `source: emulator`: the list's `[Note2] left mouse` (7Eh) and
  `[Note2] right mouse` (7Dh) are scan codes of the Schneider/Amstrad PC1512 keyboards' mouse
  keys, not the button the server sends, and the list has no middle button at all. Their
  `searched` says so at each place.

## Callees

None added. The entries cite no call the callee table decides.

## Audit

One read-only pass over `rows review` of the 24 entries. It found the three mouse entries'
first draft naming the AUX path in their `place` row without quoting the branch guard, and a
condition ("with the AUX port active") that no cited line showed. Both were fixed: the guard
(pin line 1218) and the `case` lines are now quoted, and the `place` row says only what its
two switch-and-case pairs show. The keyboard entries drew no finding.
