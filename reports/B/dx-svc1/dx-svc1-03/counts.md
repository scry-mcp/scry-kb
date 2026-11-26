# dx-svc1-03: counts

The slice's list: 28 entries, 2 of `int2f` and 26 of `int31`.

## Entries

- Written: 27. `int31` is a new dictionary of 26 entries; `0x2F/0x15/0x10` is new in `int2f`.
- Brought to the rules, already there: 1, `0x2F/0x15/0x0F`, an entry of an earlier slice.
- Not written: none.

## Rows, by party

| dictionary | entries | rows | `doc` | `dosbox-x` |
|---|---|---|---|---|
| int31 | 26 | 287 | 158 | 129 |
| int2f (my two entries) | 2 | 41 | 31 | 10 |
| total | 28 | 328 | 189 | 139 |

## Verdicts, by class

`int31`:

- `absent`: 103 notes. Every `out`/`in`/`does` doc row: INT 31h is not served. The BIOS fills the
  first 0x60 vectors with `call_default`, and `default_handler` logs the interrupt and returns
  with CB_IRET, changing no register or flag. Confirmed at run time: with DOS booted,
  `interrupt_vectors` reports INT 31h at F000:CAF0, in the DOSBox callback area.
- `place`: 26 notes, one per entry, citing the vector fill in `src/ints/bios.cpp`.

`int2f` (`0x2F/0x15/0x0F`, `0x2F/0x15/0x10`):

- `agrees`: 24 closures (`0x0F` 22, `0x10` 2).
- `differs`: 6 notes. `0x0F`: the path is read as a length-prefixed string (not ASCIZ); the
  canonical structure stores 0x0800 at 05h instead of the disc's block count; the 0x40-byte
  write sends 3Eh-3Fh from an uninitialized buffer, so no file version is stored. `0x10`: a
  request function DOSBox-X lacks is logged and still reported done in the status word; the
  invalid-function code 0x01h is never stored; nested calls are not counted.
- `absent`: 1 note in `0x0F`, the system use fields at 40h and 41h, beyond the 0x40-byte write.
- `extra`: 1 note in `0x10`, the request goes to callbacks DOSBox-X installs in its own device
  header.
- `place`: 2 notes.

## Audit

One read-only audit (opt-postwork-auditor, sonnet) over `rows review` of every entry. Nine
findings; eight stood and were fixed: the ASCIZ path name (0x150F row 4 became `differs`), the
unset 3Eh as `differs` not `absent`, two `agrees` that cited the block write alone (now cite
916-925), the place note's "every vector from 0x00 to 0x5F" (0x0A-0x0F are pointed at the IRQ
default handler later), "no driver is called" in 0x1510 (the callbacks are a device header's),
the 0x01h error code never stored in 0x1510, an `agrees` on 930 for an AX row (now 930 and 1566),
and nine row-1 sentences whose detail lay outside the heading (each now cites the line that
carries it). The ninth finding (line 3352 of `0x31/0x00/0x02` unclosed) did not stand: it is
closed `version`.

## Callees added

Three, all in `src/dos/dos_mscdex.cpp`:

- `SendDriverRequest` -> `open`: its body is a region of `0x2F/0x15/0x10`.
- `MSCDEX_Strategy_Handler` -> `none:accessor`: it latches the request header pointer and does
  nothing a row is about.
- `MSCDEX_Interrupt_Handler` -> `writes`: it performs the request and writes the status word
  into the guest's request header.

No decision already in the table was changed.

## Documents

- The official document of both dictionaries is Ralf Brown's list, already in the table
  (`rbil61`). No datasheet was needed, none was missing, no `NEEDS-OCR`.
