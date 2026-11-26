SLICE mame-cpu-01: 103 rows read (all 24 entries), 48 closures read (all `agrees`, no `unfollowed`).

`review-m68000-vectors.txt` in the slice folder was empty, because the `check` run had failed (rc=3) on a missing `m68000-sdf.cpp` in the MAME tree. I fetched the six cited m68000 files at tag mame0289 from raw.githubusercontent.com into `reader/tree`, ran `check` on the dictionary (rc=0, 0 faults) and ran `rows review` from there into `reader/review.txt`. The helper scripts and the raw verdict file are also in `reader/`.

Verdict counts: ok 122, over 28, agrees-no 1, wrong 0, vs 0, party 0, unfollowed-no 0, unreadable 0.

Everything below is not `ok`. Each is in `reader.tsv` with its evidence.

**agrees-no**
- `m68000:vector:0` closure `agrees mame 8`: the lines only build the address in `m_aob`/`m_at` and read at it (sdf 74, 100-104, 121). The store of the program counter is `m68000-sdf.cpp` 145 `m_pc = m_au`, which is not cited.

**over, document rows**
- `m68000:vector:3` rows 5, 6, 7, 8: the lines (4305-4306) say only that "the information to be stacked" is the same as for a bus error. They do not name the PC and SR, the instruction register, the accessed address or the access word. True around: `MC68000UM.raw.txt` 4181, 4186-4187, 4187-4188, 4188-4190.

**over, emulator rows**
- `m68000:vector:0` row 102: the lines show `m_da[16]`, not that it is the SSP. True around: `m68000.h` 172.
- `m68000:vector:5` row 101: the lines do not show that these are the word DIVU and DIVS handlers with a register source. True around: sdf 127011 and 134342.
- `m68000:vector:6` row 101: the lines do not show that this is the CHK word handler with a data register source. True around: sdf 71631.
- `m68000:vector:7` row 101: the lines do not show that this is the TRAPV handler. True around: sdf 94736.
- `m68000:vector:8` row 102: the lines do not show that this is MOVE to SR with a data register source. True around: sdf 84018.
- `m68000:vector:11` row 102: one generator `print` of a table entry does not show "every opcode with top four bits 1111". True around: `m68000.cpp` 481-494 and `m68000.lst` 1528.
- `m68000:vector:25` to `31` row 101 (seven rows): the lines do not show "default" or "acknowledge address". True around: `m68000.cpp` 205-211.
- `m68000:vector:32` row 101: the handler name `trap_imm4` is not in the lines. True around: sdf 93922.
- `m68000:vector:33` to `37` row 101 (five rows): the lines do not show that TRAP #n has low nibble n, so the offset (0x84 to 0x94) comes from knowledge outside the lines. They also do not show the handler name. True around: `m68000gen.py` imm4 and sdf 93922.
- `m68000:vector:33` to `37` row 102 (five rows): the lines show the pattern and mask but not that the decode table sends it to `trap_imm4`. True around: `m68000.cpp` 481-494 and sdf 93922.

One reading choice: I judged closures leniently on register or handler identity, for example that `m_da[16]` is the SSP or which instruction a `S_PRIVILEDGE` test belongs to. I flagged identity only where a sentence of an emulator note asserts it. If you want closures held to the same standard, the vector 0 SSP stores and the vector 8 privilege-violation instruction checks are the candidates.

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-cpu/mame-cpu-01/reader`: `reader.tsv` and `times.tsv` (start and end).