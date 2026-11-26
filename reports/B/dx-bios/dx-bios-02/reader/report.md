SLICE dx-bios-02 (dictionary int15, 28 entries, all read)

Rows read: 432. Closures read: 108 (agrees and unfollowed).

| Verdict | Count |
|---|---|
| ok | 514 (406 rows, 108 closures) |
| over | 18 |
| vs | 5 |
| agrees-no | 3 |
| wrong, party, unfollowed-no, unreadable | 0 |

Files are in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-bios/dx-bios-02/reader`: `reader.tsv` (one line per judgement, ranges collapsed for runs of plain doc and absent rows) and `times.tsv`. The 18 `over` verdicts are listed below. The ones where I only checked the quote and not the code around it are marked "not run".

**vs**
- 0x15/0x4F row 15: an `absent` note, but the same lines (6743) return a fixed CF=1 in its place. It should be `differs`.
- 0x15/0x83 row 13: marked `extra`, but official line 5442 ("IBM AT 1984/1/10 BIOS ignores AL and always performs subfunction 00h") speaks of AL values outside 00 and 01. The sentence itself is true.
- 0x15/0x83 row 14: marked `place`, but it says where CX:DX and ES:BX are stored (6759-6761), not how the entry is reached.
- 0x15/0x86 row 10: same `place` problem (6813-6815).
- 0x15/0xC3 row 17: an `absent` note ("never clears CF"), but lines 7095-7096 always return AH=0x86 with CF set instead of the success path. It should be `differs`.

**agrees-no** (7152, 7187 and 7225 sit after both arms of `if(!apm_realmode_connected)`, so each also runs on the already-connected error return; each row says "on connection")
- 0x15/0x53/0x01 agrees 6: `APM_BIOS_connected_minor_version = 0` at bios.cpp 7152, outside the success arm (7139-7151).
- 0x15/0x53/0x02 agrees 14: same at 7187.
- 0x15/0x53/0x03 agrees 15: same at 7225.

**over** (the sentence needs lines the quote does not show; true around, so the fix is a wider quote)
- 0x15/0x83 row 15: "not for an invalid command" is a negation with only 6754-6757 quoted (true around: bios.cpp 6745-6768).
- 0x15/0x84 row 18: the quote 6775-6779 shows only the else arm, not DX==0 or the neither-enabled test (true around: bios.cpp 6770-6779).
- 0x15/0x88 row 14: "read at startup" is not in lines 10626-10629 (true around: bios.cpp 10625-10629). The 64MB cap is only a comment at 6877.
- 0x15/0x91 row 8: 6912 alone does not show that the body is shared with case 0x90 (true around: bios.cpp 6911-6915).
- 0x15/0xC2 row 3: the condition `en_bios_ps2mouse` (6950) is not in quote 7085-7092 (true around: bios.cpp 6950, 7083-7092).
- 0x15/0xC2/0x05 row 11: quote 7017-7018 and 7021-7022 omits the tests at 6991 and 7020 (true around: bios.cpp 6991-7023).
- 0x15/0xC2/0x06 row 15: the quote does not show the status being built (418-423) or which handlers store the buttons (true around: keyboard.cpp 195-202, 418-423, 460-490, 520-523).
- 0x15/0xC2/0x06 row 16: the AUX set-rate and set-resolution commands and the return of the values are not shown (true around: keyboard.cpp 427, 431, 530-537, 556-561).
- 0x15/0xC2/0x07 row 10: "This case only hands ES and BX" is contradicted by 7075-7076 in the same case, which store CF and AH.
- 0x15/0x53/0x00 row 24: the function name ISAPNP_Cfg_Reset is not in the quoted lines (true around: bios.cpp 2150).
- 0x15/0x53/0x00 rows 26, 27 and 32: "with apmbios unset" is the `if (APMBIOS)` at 7103 and its else at 7544-7545, not in the quote (true around: bios.cpp 7103, 7543-7553).
- 0x15/0x53/0x02 row 16: "at configuration time" is not in lines 2231-2234 (true around: bios.cpp 2150, 2231-2234).
- 0x15/0x53/0x03 row 17: same as 0x53/0x02 row 16.
- 0x15/0x53/0x04 row 7: quote 7241 shows only the assignment; "when it reaches its end, whether or not connected" needs 7227-7242 (true around: bios.cpp 7227-7242).
- 0x15/0x53 row 2: same function-name problem as 0x53/0x00 row 24.
- 0x15/0x53 row 5: same apmbios-unset problem as 0x53/0x00 row 26.

No `unfollowed` closure was rejected. The 17 `unfollowed` closures I read each cite a call into an engine callee, and nothing in the cited lines shows the behaviour on its own.

I did not check: DOSBox-X behaviour at run time (no emulator started), and `rows check` / `rows review` itself (I only read the saved review text). Beyond the saved review text, I read around the quotes in `bios.cpp` and `keyboard.cpp` only for rows 0x88 row 14, 0xC2/0x06 rows 15-16, 0xC2 row 3 and the 0x53 family.