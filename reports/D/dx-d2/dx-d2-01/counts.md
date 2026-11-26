# Counts, slice dx-d2-01 (dictionary `vectors`, DOSBox-X)

## Entries

Written: 22 of 22 listed, one per key, no ranged key and no `merged.tsv`.

- `ibm-pc:vector:0x00` divide error
- `ibm-pc:vector:0x01` single step
- `ibm-pc:vector:0x02` nmi
- `ibm-pc:vector:0x03` breakpoint
- `ibm-pc:vector:0x04` into overflow
- `ibm-pc:vector:0x05` print screen
- `ibm-pc:vector:0x06` invalid opcode
- `ibm-pc:vector:0x07` no coprocessor
- `ibm-pc:vector:0x08` system timer
- `ibm-pc:vector:0x09` keyboard
- `ibm-pc:vector:0x0A` irq2
- `ibm-pc:vector:0x0B` com2 (irq3)
- `ibm-pc:vector:0x0C` com1 (irq4)
- `ibm-pc:vector:0x0D` irq5
- `ibm-pc:vector:0x0E` floppy (irq6)
- `ibm-pc:vector:0x0F` irq7
- `ibm-pc:vector:0x10` video
- `ibm-pc:vector:0x11` equipment list
- `ibm-pc:vector:0x12` memory size
- `ibm-pc:vector:0x13` disk
- `ibm-pc:vector:0x14` serial
- `ibm-pc:vector:0x15` cassette and system

Not written: none.

## Rows by party

| Party | Rows |
|---|---|
| `doc` | 46 |
| `dosbox-x` | 21 |
| Total | 67 |

Of the 46 `doc` rows, 25 are `on: is` and owe no verdict.

## Verdicts by class

| Class | Doc rows / notes |
|---|---|
| `agrees` (closures) | 19 doc rows, 37 closures |
| `differs` | 1 |
| `absent` | 1 |
| `place` | 15 |
| `extra` | 4 |

The other closures are `structure` (2), over the INT 03 dispatch block and the AUX
(IRQ12) branch of the keyboard handler.

## Callees

None added and none changed. The entries rest on DOSBox-X functions whose
calls are effects of the entry's own code (`CPU_Exception`, `PIC_ActivateIRQ`,
`CPU_Raise_NMI`, the callback stubs); no callee-table decision was needed.

## Documents

None found and none added. The official source of every entry is Ralf Brown's
Interrupt List, already in the harness as `rbil61`; this dictionary has no
datasheet, no capture and no NEEDS-OCR.

## Changes to the drafted entries

The entries were drafted earlier in this slice and brought to the rules here:

- `0x02` row 3: `vs` was `place` over a behaviour; now `extra`, subject `does`.
- `0x05` row 3: the hedge "normally" of line 512 was dropped; restored.
- `0x05` row 4: the sentence said "on the 80186 and later", which the quoted
  lines 528-529 do not say; the clause is gone.
- `0x05` row 5: the `place` note carried a behavioural consequence; the note now
  states only where the handler is.
- `0x09`: the `agrees` for row 2 cited the PCjr branch, which raises the NMI
  instead; it is now one `differs` note naming row 2, with the agreeing half in
  its sentence.
- `0x11`: `agrees` for row 2 did not say that a Weitek coprocessor sets bit 24
  of EAX; that is now an `extra` note and the verdict no longer claims line 6181.
- `0x0A` row 1: the sentence said "IRQ9 on the AT", which the quoted overview
  line and block header do not say; the era is gone.
- `0x0E`: the audit found the `agrees` for row 2 cited only the raise helper and
  its caller, not the completion path of `exec_finish`; the closure now cites
  `floppy.cpp 1376-1379` as a third place.
- `0x11` row 4: the `extra` note said "as well as the equipment word" from a
  single line; it now also quotes `bios.cpp 6182` where the word is stored.

A second writer session (name `writer-b5`) worked the same `vectors.json`
concurrently and added two `agrees` places the earlier draft lacked: the
IDIVW word check at `instructions.h 751` (0x00 row 3) and the trap-flag gate at
`prefix_none.h 786-791` (0x01 row 2). Its edit script is visible in this
session's stream at the same time; they are in the file, the check accepts
them, and they are correct. The `INTERRUP.A 527` quote that 0x05 row 4 now
carries also appeared in that window, but I did not see the call that added it.
This report claims them as part of the slice's state, not as its own edits.
