**SLICE** dx-bios-02 (dictionary int15, 28 entries)

**FIXED** (26 of the 26 reader lines that were not `ok`; all are in `corrector/corrections.tsv`)
- **vs, 5 lines:**
  - 0x4F row 15 and 0xC3 row 17: `absent` became `differs`, because the same lines return a fixed answer (CF set, AH 0x86).
  - 0x83 row 13: line 5442 ("AT 1984/1/10 BIOS ignores AL") is now doc row 17 instead of a `version` closure, and row 13 is `differs` naming it.
  - 0x83 row 14: removed, because the `agrees` on 6759-6761 and 6760 already show those stores.
  - 0x86 row 10: the CX:DX half is dropped for the same reason. The pointer half stays as an `extra` note on 6814 and says only that the pointer is the fixed BIOS_WAIT_FLAG_TEMP.
- **agrees-no, 3 lines** (0x53/0x01, 0x53/0x02, 0x53/0x03): each `agrees` is replaced by a `differs` note on the same doc row. It quotes the `if(!apm_realmode_connected)` line and both arms. The store of `APM_BIOS_connected_minor_version = 0` follows both arms, so it also runs on the already-connected error.
- **over, 18 lines:** a wider quote (condition lines, function header, whole case) or a trimmed sentence, as the reader asked.

**KEPT** (0)

**CHECK**
- int15: `rows check --partial` exit 0 (35 entries, 2520 items, 0 open, 0 faults). The seven entries of other slices are unchanged.

**ALSO CHANGED** (not refuted by the reader; I changed these after sweeping the slice for the same slips)
- 0x84 row 16 and row 19: added the DX==0, DX==1 and joystick-enabled tests, so the "other DX" and "neither enabled" sentences now have their conditions in the quote.
- 0x53/0x01 row 9, 0x53/0x02 row 18, 0x53/0x03 row 20: added the `if(!apm_realmode_connected)` line, so "on connection" is shown.
- 0xC2/0x06 row 15: the sentence no longer claims the button states. A row is capped at 6 quotes, and row 14 already covers the buttons.

`review-int15.txt` is regenerated in the slice folder.

**QUESTIONS**
- The `version` closure on 0x83 line 5442 became a doc row because that line speaks of AL. If you want version lines about another product to stay closed as `version`, the 0x83 row 13 `extra` note needs another way out.
- 0xC2/0x06 rows 15 and 16 stay in the `place` class, as the reader accepted. They say where values come from rather than how the entry is reached.