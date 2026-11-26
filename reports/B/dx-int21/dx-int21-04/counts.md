# dx-int21-04 counts

Slice: dx-int21 slice 04, entries.tsv holds 28 keys of INT 21h.

## Entries

- Written in this session: 21 new entries.
  - `0x21/0x43`, `0x21/0x43/0x00`, `0x21/0x43/0x01`
  - `0x21/0x44`, `0x21/0x44/0x02`, `0x21/0x44/0x03`, `0x21/0x44/0x09`,
    `0x21/0x44/0x0A`, `0x21/0x44/0x0B`, `0x21/0x44/0x0D`, `0x21/0x44/0x0E`,
    `0x21/0x44/0x11`
  - `0x21/0x45`, `0x21/0x46`, `0x21/0x47`, `0x21/0x48`, `0x21/0x49`, `0x21/0x4A`,
    `0x21/0x4B`, `0x21/0x4D`, `0x21/0x4F`
- Carried from `seed/int21.json` and already in the dictionary, checked again and left
  closing: `0x21/0x44/0x00`, `0x21/0x44/0x01`, `0x21/0x44/0x06`, `0x21/0x44/0x07`,
  `0x21/0x44/0x08`, `0x21/0x4C`, `0x21/0x4E`.
- Not written: none of the 28.

## Rows of the 21 new entries

- By party: 180 `doc`, 56 `dosbox-x`.
- Notes of dosbox-x by `vs`: 21 `place`, 14 `extra`, 21 `differs`, 0 `absent`.
- Verdict closures: 82 `agrees`, 51 `unfollowed`.

## Dictionary state

`rows check --partial int21.json`: exit 0.
113 entries, 11192 items, 0 open, 0 faults.

## Callees

Added as `engine` (with the name also added to the dictionary's `engine` list):
`DOS_DuplicateEntry`, `DOS_ForceDuplicateEntry`, `DOS_AllocateMemory`,
`DOS_FreeMemory`, `DOS_SetFileAttr`, `DOS_IOCTL_AX440D_CH08`,
`DOS_IOCTL_AX440D_CH48`, `WriteToControlChannel`, `ReadFromControlChannel`,
`DOS_Execute`, `XMS_DOS_LocalA20DisableIfNotEnabled_XMSCall`,
`XMS_DOS_LocalA20DisableIfNotEnabled`.

Added as `none`: `isRemote` (`none:accessor`), `block`, `DOS_ParamBlock`,
`LoadData` (`none:copy`), `strncpy` (`none:libc`).

Changed, each reported in the closing message: `DOS_ResizeMemory`
(`shared:ibm-pc:call:0x21/0x4A` -> `engine`) and `DOS_FreeProcessMemory`
(`shared:ibm-pc:call:0x21/0x49` -> `engine`), because neither entry holds the
function's body as a region.

## Documents

No document found or added, none missing, no NEEDS-OCR: every entry of this slice
quotes Ralf Brown's list, the dictionary's official document, except the two parent
entries (`0x21/0x43`, `0x21/0x44`), which are `source: emulator` because the list has
no section for those families, only for their subfunctions.

## Build closures

`0x21/0x43/0x00` and `0x21/0x43/0x01` close the handler's preprocessor arms with one
`build` closure over `dos.cpp` 1358-2275, the arms the lister reports for a nested
case; every `#if` in that range is decided by a name the file does not define.

## Audit

One read-only audit (`opt-postwork-auditor`, sonnet) over `review-mine.txt`: 7 findings.
Verified against the sources; 6 fixed (0x21/0x44 row 1's AL=0Bh case, 0x21/0x44/0x09 rows
10 and 15, 0x21/0x44/0x11 row 10's error code, 0x21/0x4E row 31's volume-label
exemption, 0x21/0x44/0x06 row 12's citation split, and the hedge of 0x21/0x44/0x09
row 10); 1 rejected, the `unfollowed` on 0x21/0x45 row 4, because the callee is `engine`
and the out-parameter `&reg_ax` is exactly the unread part, and no other verdict class
can cite it.
