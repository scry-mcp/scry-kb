# Slice dx-d4-05: the ports of 0238h to 02B9h, the dictionary `ports`

## Entries

- Written: 30 of the 30 keys of `entries.tsv`, ports 0238h-02B9h.
- Not written: none.
- Merged keys: none. Every listed key is a section of the list, so no `merged.tsv` was
  written. Two keys carry two list sections of the same range (0258h-0259h has the Neat
  chipset and the AT RAMBANK board; 026Eh-026Fh has the Dell EPP and the Intel 82091AA),
  and each is one entry whose region holds both sections.
- The entries were already in the file from an earlier run of this slice. This session read
  every one against the list, changed what did not stand and added what its section was
  missing; none was written twice.

## Rows

- 179 rows: 85 `doc`, 94 `dosbox-x`.
- `doc` rows by subject: 82 `is`, 2 `write`, 1 `read`.
- Notes by class: 51 `place`, 36 `extra`, 3 `differs`, 4 `absent`.
- Verdicts, by the class that closes them: 1 `differs` and 2 `absent` on the Dell entry's
  read/write rows, 2 `differs` and 2 `absent` on the two bus-mouse entries; no `agrees` and
  no `unfollowed`, since every other `doc` row is `is` and owes no verdict.
- Official lines closed: 16 `see-also`, 4 `layout`.

## What changed from the file as it stood

- Three regions stopped before their section's register tables, so the entry did not cover
  its section: 0240h-024Fh (73 lines, tables P0545-P0549), 0279h (58 lines, tables P0550-
  P0551) and 0288h-028Fh (3 lines). The regions now run to the next section and the tables
  have their rows.
- The bus-mouse rows dropped the list's `?` ("?W", "R?"); the hedge is back. Their read and
  write notes were `extra` although the InstallCheck line speaks of a read at the ID port;
  they are now `differs` on that row and `absent` on the port table.
- The alternate RTC row said the 0340h copy was the second; the list says it is the first.
- Every note about a port that no device answers now says so ("with no device at these
  ports"), because `gusbase` and `sbbase` are configurable and can both land in this range;
  the old wording stated the 0FFh read as unconditional and contradicted this slice's own
  GUS place note.
- 0258h-0259h and 026Eh-026Fh gained their second list section (AT RAMBANK, Intel 82091AA).

## Coverage

- `rows check --partial` (the whole dictionary, 150 entries): exit 0, 3439 items, 0 open,
  0 faults.
- `rows check` without `--partial`: exit 0.

## Review

- `opt-postwork-auditor` (sonnet) read the whole `rows review` of the 30 entries and reported
  six findings. Each was read against the cited line before acting:
  - the alternate RTC row's reversed copies, the bus-mouse notes' `extra` where the
    InstallCheck speaks of a read, and the bus-mouse rows' dropped `?` were findings 1-3,
    already fixed in this pass before the audit returned;
  - the same rows dropped the list's "(revision number???)"; the hedge is now in row 2 of
    both bus-mouse entries;
  - 0x2AB's row said the default 02ABh was "one of" the alternates; it now says the adapter
    also sits at them;
  - the Plug-and-Play note gave the PnP BIOS as the condition, but the code tests
    `ISAPNPPORT`, set by `isapnpport` (default `auto`, which follows the BIOS); the note and
    its quotes now say so.
- The audit's three coverage observations (the AT RAMBANK block, the Intel 82091AA block, and
  0x288..0x28F's selectable line) were the three gaps already closed in this pass.

## Callees

- None added and none changed. The slice cites no callee of the table: every DOSBox-X note
  rests on handler installation lines or on the I/O dispatcher's own bodies.

## Documents

- The official document is Ralf Brown's list, already in the tool.
- Datasheets found or added: none needed, and no `NEEDS-OCR`.
