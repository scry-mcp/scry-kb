Done. The closing report, in the order the mandate fixes:

**SLICE** dx-int21-04 (lane dx-int21, dictionary `int21`, emulator dosbox-x).

**WRITTEN** 28 of 28. Twenty-one written in this session: `0x21/0x43`, `0x21/0x43/0x00`, `0x21/0x43/0x01`, `0x21/0x44`, `0x21/0x44/0x02`, `0x21/0x44/0x03`, `0x21/0x44/0x09`, `0x21/0x44/0x0A`, `0x21/0x44/0x0B`, `0x21/0x44/0x0D`, `0x21/0x44/0x0E`, `0x21/0x44/0x11`, `0x21/0x45`, `0x21/0x46`, `0x21/0x47`, `0x21/0x48`, `0x21/0x49`, `0x21/0x4A`, `0x21/0x4B`, `0x21/0x4D`, `0x21/0x4F`. Seven carried from `seed/int21.json` and already in the dictionary, checked again and left closing: `0x21/0x44/0x00`, `0x21/0x44/0x01`, `0x21/0x44/0x06`, `0x21/0x44/0x07`, `0x21/0x44/0x08`, `0x21/0x4C`, `0x21/0x4E`. Of the 21: 180 doc rows and 56 dosbox-x notes (21 place, 14 extra, 21 differs), closed by 82 `agrees` and 51 `unfollowed`.

**NOT WRITTEN** none.

**CHECK** `rows check --partial int21.json`: exit 0. 113 entries, 11192 items, 0 open, 0 faults.

**DOCUMENTS** none found, added or missing, and no NEEDS-OCR: every entry quotes Ralf Brown's list, already in the table. The two parent entries `0x21/0x43` and `0x21/0x44` are `source: emulator` with `searched` filled, because the list has no section for those families, only for their subfunctions.

**OLD ENTRY WRONG** no contradiction found. The old entries stated only what the emulator's case does and did not quote the official side; every statement they made about the code matched the lines (the resize's error-7 exception and the remote-drive word included).

**QUESTIONS** one check rule I believe is wrong: an `agrees` cannot cite a guest register handed to a callee by address (`DOS_DuplicateEntry(reg_bx,&reg_ax)`), so `0x21/0x45` row 4 ("On success AX holds the new handle") can only be `unfollowed`, which a reader prints as "not established" although the out-parameter is in the cited line. A note or an `agrees` that cites an out-argument of a callee would close it; today there is no such class.

**CALLEES** added as `engine` (name also in the dictionary's `engine` list): `DOS_DuplicateEntry`, `DOS_ForceDuplicateEntry`, `DOS_AllocateMemory`, `DOS_FreeMemory`, `DOS_SetFileAttr`, `DOS_IOCTL_AX440D_CH08`, `DOS_IOCTL_AX440D_CH48`, `WriteToControlChannel`, `ReadFromControlChannel`, `DOS_Execute`, `XMS_DOS_LocalA20DisableIfNotEnabled_XMSCall`, `XMS_DOS_LocalA20DisableIfNotEnabled`. Added as `none`: `isRemote` (accessor), `block`, `DOS_ParamBlock`, `LoadData` (copy), `strncpy` (libc). Changed, with the reason in `counts.md`: `DOS_ResizeMemory` from `shared:ibm-pc:call:0x21/0x4A` to `engine`, and `DOS_FreeProcessMemory` from `shared:ibm-pc:call:0x21/0x49` to `engine`, because neither entry holds the function's body as a region — the first became red when my `0x21/0x4A` appeared, the second when my `0x21/0x49` did.

The audit's seven findings were each verified against the sources; six fixed (the two I had also caught myself), one rejected as described in QUESTIONS. `counts.md`, `times.tsv`, `review-int21.txt` and `review-mine.txt` are in the slice folder.