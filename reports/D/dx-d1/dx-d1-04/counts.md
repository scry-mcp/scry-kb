# dx-d1-04, dictionary `keys`

## Entries

Written: 28.
- keys:input:f10, keys:input:f11, keys:input:f12, keys:input:f2, keys:input:f3,
  keys:input:f4, keys:input:f5, keys:input:f6, keys:input:f7, keys:input:f8,
  keys:input:f9, keys:input:g, keys:input:grave, keys:input:h, keys:input:home,
  keys:input:i, keys:input:insert, keys:input:j, keys:input:k, keys:input:l,
  keys:input:left, keys:input:leftbracket, keys:input:m, keys:input:minus,
  keys:input:n, keys:input:o, keys:input:p, keys:input:pagedown

Not written: none. No key of the list was merged into a ranged entry: each name is its
own entry, so there is no `merged.tsv`.

## Rows

84 rows, 119 quotes.
- By party: 56 `doc`, 28 `dosbox-x`.
- By verdict class: 28 `agrees` (one per entry, on its doc row 2, the case arm that stores
  the make code); no `differs`, `absent` or `unfollowed`. Tests and function keys owe a
  verdict on one doc row only, since the naming row is `on: is`.
- Notes: 28 `place`, each naming the `KBD_*` arm and the dispatcher path; four of them
  (home, insert, left, pagedown) also cite the `extend` prefix lines.
- Closures over emulator lines: 28 `key` (the switch) and 28 `structure` (the reset return).

## Callees

None added or changed. The emulator's side is quoted through `lines` regions and case arms,
and no followed call carries any row's behaviour.

## Documents

None found and none missing. The official document is Ralf Brown's list (INTERRUP.A,
Table 00006, already at its pin); no datasheet applies to a scan code table.

## Audit

One read-only audit over `rows review` of the 28 entries. Two findings on f11, both
verified by reading the lines and both fixed: row 2 dropped the note's second origin of
55h (other extended keyboards) and row 1 called 55h a second making of the same key
instead of the entry the note marks. Every `agrees` was rechecked against its doc row's
code; none departed.

## Tool faults met

`rows check` refuses a region's `lines` given as a JSON number: it must be the string
`a-b` or `a`.
