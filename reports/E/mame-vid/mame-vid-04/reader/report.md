SLICE mame-vid-04 (lane mame-vid, MAME dictionaries `sega315_5313-device`, `sega315_5313`, `sega315_5313-regs`, `sega315_5313-commands`)

Rows read: 179 (device 20, registers 55, regs 80, commands 24). Closures read: 0 verdict closures. No `agrees` or `unfollowed` closure exists in this slice. Every closure printed is `decode`, `structure`, `parent`, `dead` or `build`, and I did not judge those.

I wrote `reader.tsv` and `times.tsv` in the reader folder.

Verdicts: ok 125, over 54, wrong 0, vs 0, party 0, agrees-no 0, unfollowed-no 0, unreadable 0.

The `over` rows fall into the groups below. Each one is true in the source, and the fix is a wider quote. The per-row evidence with the line numbers is in `reader.tsv`.

- **A bit number or role that lives only in a macro or header definition that is not quoted** (fix: quote the macro line).
  - Bit numbers from a macro:
    - `device` 109, 115, 117, 119.
    - `regs` 0x100/102, 0x101/102, 0x111/102, 0x112/102.
    - `commands` 0x00..0x7F/103, 0x80..0xBF/102, 0xC0..0xFF/103.
    - `sega315_5313` HV counter read 103.
  - Roles from a macro name that is the only line quoted:
    - `regs` 0x113/101, 0x114/101, 0x115/101, 0x116/101 (low, high and middle bytes).
    - `regs` 0x10A/101 (what the counter reloads from).
    - `regs` 0x100/101 and 0x101/101 ("horizontal" and "vertical" interrupt come from the comments at lines 45 and 65).
  - Code values from the header: `commands` 0x80..0xBF/102 and 0xC0..0xFF/102 (`315_5313.h:137-143`).
- **"byte offsets" without the `switch (offset << 1)` line (:1318 for reads, :897 for writes).** `sega315_5313` rows 101 of data read, data write, status read, control write, HV read, HV write, PSG write, PSG read and unmapped. The PSG ones also claim "as the sound chip port", which the case labels alone do not show.
- **"By register 0x0F" when the line is only a call to `vdp_address_inc` (the add is at 419-420).** `sega315_5313` data write 104 and 105, `regs` 0x10F/101, `commands` 0x00..0x7F/110 and 0xC0..0xFF/105.
- **A condition (the enclosing else or the `if`) that the quote omits.**
  - Control-port rows: "With none pending" is the outer else at 869-873. This affects `sega315_5313` control port write 104 and 106, `regs` 0x200/101 and 0x201/101.
  - "With no fill pending" in data write 105.
  - The `m_use_cram` condition (:463) in data write 109.
  - The `m_use_alt_timing` condition in `device` 113 and 114.
- **A claim that depends on the bodies under a bare test.**
  - `regs` 0x117/102 and `commands` 0x00..0x7F/101, 0x80..0xBF/101 and 0xC0..0xFF/101 quote only the DMA type test, not the transfer, fill or copy it starts.
  - `regs` 0x101/105 quotes only the `DMA_ENABLE` test at line 827, not the fill under it.
  - `regs` 0x101/104 sets a local `vblank` but the status bit (line 1146) is not quoted.
- **Tables or absences that the quote does not show.**
  - The four VC tables (HV counter read 107 to 110) skip their middle lines. I checked the whole tables with a script and the claims hold (true around :1152-1239).
  - Unmapped read 103 and unmapped write 101 rest on "no other case label", and the quote does not show the whole switch.
  - `device` 120 quotes only the non-flipped sprite branch (the flipped one is at 1546-1547).

Full list of non-ok rows (dictionary, entry, row, evidence):

- device `chip:device:sega315_5313`: 109, 113, 114, 115, 117, 119, 120.
- sega315_5313 `0x00..0x03:read`: 101, 102.
- sega315_5313 `0x00..0x03:write`: 101, 104, 105, 109.
- sega315_5313 `0x04..0x07:read`: 101.
- sega315_5313 `0x04..0x07:write`: 101, 104, 106.
- sega315_5313 `0x08..0x0F:read`: 101, 103, 107, 108, 109, 110.
- sega315_5313 `0x08..0x0F:write`: 101.
- sega315_5313 `0x10..0x17:write`: 101.
- sega315_5313 `0x10..0x17:read`: 101.
- sega315_5313 `0x18..0x1F`: 101, 103.
- regs: 0x100/101, 0x100/102, 0x101/101, 0x101/102, 0x101/104, 0x101/105, 0x10A/101, 0x10F/101, 0x111/102, 0x112/102, 0x113/101, 0x114/101, 0x115/101, 0x116/101, 0x117/102, 0x200/101, 0x201/101.
- commands: 0x00..0x7F/101, 0x00..0x7F/103, 0x00..0x7F/110, 0x80..0xBF/101, 0x80..0xBF/102, 0xC0..0xFF/101, 0xC0..0xFF/102, 0xC0..0xFF/103, 0xC0..0xFF/105.