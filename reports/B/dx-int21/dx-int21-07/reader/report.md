SLICE dx-int21-07

- Entries read: 26 (`0x21/0x71` with 18 of its sub-functions, the `0x73` family, `0xE0`, `0xEF`)
- Rows read: 259
- Closures read: 320
- Verdicts: 503 `ok`, 56 `over`, 14 `agrees-no`, 5 `vs`, 1 `wrong`, 0 `unreadable`, 0 `unfollowed-no`, 0 `party`

Written to `dx-int21-07/reader/reader.tsv` (one verdict per printed row and closure; checked mechanically against `rows review`), times in `reader/times.tsv`.

Every line that is not `ok`:

```
ibm-pc:call:0x21/0x71	1	over	3338 says only "INT 21 - Windows95 - LONG FILENAME FUNCTIONS"; AH=71h is 3339 and "DOS 7+" is inferred from 3369 (true around: rbil61:INTERRUP.H 3339,3369)
ibm-pc:call:0x21/0x71	9	over	3266-3270 show the default but not that AL=0Dh has no case of its own (true around: dosbox-x:src/dos/dos.cpp 3214-3271, the switch has no 0x0d)
ibm-pc:call:0x21/0x71/0x39	1	over	3414 gives MAKE DIRECTORY only; "from an ASCIZ long name" is 3416 (true around: rbil61:INTERRUP.H 3416)
ibm-pc:call:0x21/0x71/0x39	6	over	5392-5397 show copy, quotes and strip; "before making the directory" needs the DOS_MakeDir call at 5398, not cited (true around: dosbox-x:src/dos/dos.cpp 5398)
ibm-pc:call:0x21/0x71/0x39	agrees dosbox-x 1	agrees-no	5398-5400 show the call DOS_MakeDir(name1) and the success reporting; the directory is made in DOS_MakeDir's body, held by the shared entry ibm-pc:call:0x21/0x39 (callee decision shared), and no line of it is cited
ibm-pc:call:0x21/0x71/0x3A	1	over	3425 gives REMOVE DIRECTORY only; "from an ASCIZ long name" is 3427 (true around: rbil61:INTERRUP.H 3427)
ibm-pc:call:0x21/0x71/0x3A	6	over	5411-5416 show copy, quotes and strip; "before the call" needs the DOS_RemoveDir call at 5417, not cited (true around: dosbox-x:src/dos/dos.cpp 5417)
ibm-pc:call:0x21/0x71/0x3A	agrees dosbox-x 1	agrees-no	5417-5419 show the call DOS_RemoveDir(name1) and the success reporting; the removal is in DOS_RemoveDir's body, the shared entry ibm-pc:call:0x21/0x3A, and no line of it is cited
ibm-pc:call:0x21/0x71/0x3B	1	over	3436 gives CHANGE DIRECTORY only; "to an ASCIZ long name" is 3438 (true around: rbil61:INTERRUP.H 3438)
ibm-pc:call:0x21/0x71/0x3B	6	over	5431-5436 show copy, quotes and strip; "before the call" needs the DOS_ChangeDir call at 5437, not cited (true around: dosbox-x:src/dos/dos.cpp 5437)
ibm-pc:call:0x21/0x71/0x3B	agrees dosbox-x 1	agrees-no	5437-5439 show the call DOS_ChangeDir(name1) and the success reporting; the change happens in DOS_ChangeDir's body, the shared entry ibm-pc:call:0x21/0x3B, and no line of it is cited
ibm-pc:call:0x21/0x71/0x41	1	over	3447 gives DELETE FILE only; "given by an ASCIZ long name" is 3449 (true around: rbil61:INTERRUP.H 3449)
ibm-pc:call:0x21/0x71/0x41	9	over	5456 alone shows the call takes only name1; the negation that CL and CH reach nothing needs the whole body (true around: dosbox-x:src/dos/dos.cpp 5448-5463)
ibm-pc:call:0x21/0x71/0x41	10	over	5450-5455 show copy, quotes and strip; "before deleting" needs the DOS_UnlinkFile call at 5456, not cited (true around: dosbox-x:src/dos/dos.cpp 5456)
ibm-pc:call:0x21/0x71/0x41	agrees dosbox-x 1	agrees-no	5456-5458 show the call DOS_UnlinkFile(name1) and the success reporting; the deletion is in DOS_UnlinkFile's body, the shared entry ibm-pc:call:0x21/0x41, and no line of it is cited
ibm-pc:call:0x21/0x71/0x43	1	over	3465 gives EXTENDED GET/SET FILE ATTRIBUTES only; "times" and "physical size of a compressed file" are 3473-3492 (true around: rbil61:INTERRUP.H 3473-3492)
ibm-pc:call:0x21/0x71/0x43	7	over	5469-5474 show copy, quotes and strip; "before acting" needs the switch at 5475, not cited (true around: dosbox-x:src/dos/dos.cpp 5475)
ibm-pc:call:0x21/0x71/0x43	8	over	5576-5577 show the default and E_Exit, not that a BL above 8 reaches it; that needs the case list of the switch (true around: dosbox-x:src/dos/dos.cpp 5475-5578)
ibm-pc:call:0x21/0x71/0x43	10	vs	setting a time is what doc row 3b (3475-3477) and row 3c (3485-3487) speak of, so this is a differs naming that row, not an extra; a build where the branch returns CF set is an observable answer
ibm-pc:call:0x21/0x71/0x43	agrees dosbox-x 3a	agrees-no	the BL=0 half is shown (5479 accessor fills attr_val, 5480 stores CX); the BL=1 half only calls DOS_SetFileAttr(name1,reg_cx), an engine callee the table does not follow, so the setting is not established; that half needs an unfollowed
ibm-pc:call:0x21/0x71/0x43	agrees dosbox-x 3b	agrees-no	BL=3 and BL=4 are shown, but the BL=5 branch sets the access date from DI and also the access time of day from CX (5533, 5536 pass &time for 0x05), which 3481-3482 and the row do not say: it does more than the row
ibm-pc:call:0x21/0x71/0x43	agrees dosbox-x 3c	agrees-no	BL=7 and BL=8 are shown, but 5562-5563 also store the access time in CX for BL=6, while 3484 and the row give only DI for 06h: it does more than the row
ibm-pc:call:0x21/0x71/0x47	1	over	3501 gives GET CURRENT DIRECTORY only; "of a drive" and "as an ASCIZ path" are 3503-3504 (true around: rbil61:INTERRUP.H 3503-3504)
ibm-pc:call:0x21/0x71/0x47	7	over	3514-3515 say "the value indicated by AX=71A0h", not that the value is the maximum path (true around: rbil61:INTERRUP.H 3738, DX = maximum length of path)
ibm-pc:call:0x21/0x71/0x47	10	vs	row 7 is advice to the caller (an is row, owes no verdict) and the line only shows the handler writes strlen+1 bytes it was given; nothing there departs from a buffer the caller was told to size, so the differs shows no difference
ibm-pc:call:0x21/0x71/0x4E	1	over	3520 gives FIND FIRST MATCHING FILE only; "ASCIZ long filespec" is 3526 (true around: rbil61:INTERRUP.H 3526)
ibm-pc:call:0x21/0x71/0x4E	12	over	5603-5608 show copy, quotes and strip; "before the search" needs the DOS_FindFirst call at 5629, not cited (true around: dosbox-x:src/dos/dos.cpp 5629)
ibm-pc:call:0x21/0x71/0x4E	13	over	5622-5626 show only the full-table branch: that the handle is a PSP file slot wrapping a device is 5643-5658, and 0x04 is DOSERR_TOO_MANY_OPEN_FILES (include/dos_inc.h:449), neither cited
ibm-pc:call:0x21/0x71/0x4E	14	over	5629-5640 show DOS_FindFirst called by the emulator; "returns its result" is the success branch that writes the record and sets AX/CX at 5641-5667, not cited
ibm-pc:call:0x21/0x71/0x4E	agrees dosbox-x 5	agrees-no	5603 shows only the DS:DX half; that both * and *.* match is inside DOS_FindFirst (shared to 0x21/0x4E) and the trailing \* -> .* rewrite at 5627-5628, neither cited
ibm-pc:call:0x21/0x71/0x4E	agrees dosbox-x 7	agrees-no	AX=handle is shown at 5661; CX is reg_cx=c, and that c is the Unicode conversion flag value is DOS_DTA::GetFindData (src/dos/dos_classes.cpp 604-606), not cited
ibm-pc:call:0x21/0x71/0x4E	closed dosbox-x:src/dos/dos.cpp 5669	wrong	5669 is dos.errorcode=error in this call's own else branch (5668-5673) and is already cited by the agrees on row 8; the reason "not by this one" is false here
ibm-pc:call:0x21/0x71/0x4F	1	over	3575 gives FIND NEXT MATCHING FILE only; "Continue the search started by AX=714Eh" is 3577 (true around: rbil61:INTERRUP.H 3577)
ibm-pc:call:0x21/0x71/0x4F	9	vs	official 3581-3582 speak of exactly this (AH = 4Fh undocumented, AL becomes the low byte of the handle), so it is an extra whose subject an official line speaks of; it restates row 5
ibm-pc:call:0x21/0x71/0x4F	10	over	5687 shows the call to DOS_FindNext only; "returns its result" is the success branch at 5688-5694, not cited
ibm-pc:call:0x21/0x71/0x4F	11	over	5681-5685 show DOSERR_INVALID_HANDLE and the return before the search; the numeric 0x06 is include/dos_inc.h:451, not cited
ibm-pc:call:0x21/0x71/0x4F	agrees dosbox-x 5	agrees-no	AH/AL are shown at 5694 (reg_ax=0x4f00+handle); CX is reg_cx=c, and that c is the Unicode conversion flag value is DOS_DTA::GetFindData (src/dos/dos_classes.cpp 604-606), not cited
ibm-pc:call:0x21/0x71/0x56	1	over	3593 gives RENAME FILE only; directory, the two ASCIZ long names and "to another" are 3595-3596 (true around: rbil61:INTERRUP.H 3595-3596)
ibm-pc:call:0x21/0x71/0x56	7	over	5705-5716 show both copies, quotes and strips; "before renaming" needs the DOS_Rename call at 5717, not cited (true around: dosbox-x:src/dos/dos.cpp 5717)
ibm-pc:call:0x21/0x71/0x56	agrees dosbox-x 1	agrees-no	5717-5719 show the call DOS_Rename(name1,name2) and the success reporting; DOS_Rename is an engine callee the table does not follow, so the renaming is not established and that needs an unfollowed
ibm-pc:call:0x21/0x71/0x6C	1	over	3685 gives CREATE OR OPEN FILE only; "by ASCIZ long name" is 3690 and "the long filename form of AX=6C00h" is 3687,3701 (true around: rbil61:INTERRUP.H 3690,3701)
ibm-pc:call:0x21/0x71/0x6C	10	over	5794-5799 show the copy, quotes and strip; "before opening" needs the DOS_OpenFileExtended call at 5800, not cited (true around: dosbox-x:src/dos/dos.cpp 5800)
ibm-pc:call:0x21/0x71/0x6C	agrees dosbox-x 7	agrees-no	5801 shows CALLBACK_SCF(false) only; AX=CX's handle and the action taken are written by DOS_OpenFileExtended (engine), whose body sets 1, 3 and the handle (src/dos/dos_files.cpp 1431-1480), not cited
ibm-pc:call:0x21/0x71/0xA1	1	over	3758 gives "FindClose" - TERMINATE DIRECTORY SEARCH only; "started by AX=714Eh" is 3765-3766 (true around: rbil61:INTERRUP.H 3765-3766)
ibm-pc:call:0x21/0x71/0xA1	7	over	5855-5859 show DOSERR_INVALID_HANDLE and the return before any release; the numeric 0x06 is include/dos_inc.h:451, not cited
ibm-pc:call:0x21/0x71/0xA0	1	over	3729 gives GET VOLUME INFORMATION only; "file system name, flags and name and path limits" is 3732-3739 (true around: rbil61:INTERRUP.H 3732-3739)
ibm-pc:call:0x21/0x71/0xA0	11	over	5836 shows the test alone; "only" needs the body 5833-5846 (no other use of reg_cx) and the 4-byte write is 5837, not cited
ibm-pc:call:0x21/0x71/0xA6	1	over	3805 gives GET FILE INFO BY HANDLE only; "about an open file" is 3829-3830 (true around: rbil61:INTERRUP.H 3829-3830)
ibm-pc:call:0x21/0x71/0xA6	8	over	5948-5951 show the serial, size, links and the handle in buf[48]; "identifies the file only in this session" needs the handle's origin, the Files index found at 5898-5900, not cited
ibm-pc:call:0x21/0x71/0xA6	9	over	5889 gives the 0x1234 default; that a drive may report its own serial is 5903-5912, and that st_nlink is the host's needs DOS_GetFileAttrEx at 5916, neither cited
ibm-pc:call:0x21/0x71/0xA7	1	over	3833 gives FILE TIME TO DOS TIME only; the other direction is the second header at 3850, not cited (true around: rbil61:INTERRUP.H 3850)
ibm-pc:call:0x21/0x71/0xA8	1	over	3866 gives GENERATE SHORT FILENAME only; "from a long filename" is 3868 and "the filesystem's own algorithm" is 3881 (true around: rbil61:INTERRUP.H 3868,3881)
ibm-pc:call:0x21/0x71/0xA8	11	vs	the note restates row 8 (6017-6028 add no numeric tail) and shows a truncation computed in the handler; that it is computed there is not an observable difference from "the same algorithm as the filesystem", and no name is shown where the two would differ
ibm-pc:call:0x21/0x71/0xA9	1	over	3891 gives SERVER CREATE OR OPEN FILE only; "as a real-mode server" is 3907 and "the long filename form of AX=6C00h" is 3893,3908 (true around: rbil61:INTERRUP.H 3893,3907)
ibm-pc:call:0x21/0x71/0xA9	4	over	3895 says only "DX = action (see #01781)"; what the action does with an existing or missing file is the table at 3703-3708, not cited
ibm-pc:call:0x21/0x71/0xA9	11	vs	official 3904-3906 already say CF set with AX=0x7100h when unsupported, so the note's subject is spoken of; the "whatever BX, CX, DX, SI and DI hold" half is rows d2-d6
ibm-pc:call:0x21/0x71/0xAA	1	over	3910 gives CREATE SUBST only; terminate and query are the sections at 3921 and 3933, not cited (true around: rbil61:INTERRUP.H 3921,3933)
ibm-pc:call:0x21/0x71/0xAA	3b	over	6063 shows the create branch and 6111 the query branch; the terminate branch's refusal is at 6088-6089, not cited
ibm-pc:call:0x21/0x71/0xAA	agrees dosbox-x 2a	agrees-no	6070-6078 show the drive from reg_bl and the mount, but the path is copied from DS:DX at 6067, not cited
ibm-pc:call:0x21/0x71/0xAA	agrees dosbox-x 4	agrees-no	6067 shows the BH=0 half only; the BH=2 half, the buffer written at 6114, is not cited
ibm-pc:call:0x21/0x71/0x60	1	over	3605 gives "TRUENAME" - CANONICALIZE PATH; "undocumented" is 3621-3622 (true around: rbil61:INTERRUP.H 3621-3622)
ibm-pc:call:0x21/0x71/0x60	2	over	3607,3639,3659 give CL = 00h/01h/02h and 3637,3657 the CL=1 and CL=2 titles; what CL=0 gives comes from 3605, not cited
ibm-pc:call:0x21/0x71/0x60	12	over	5729-5740 show the DS:SI copy and no reg_ch; "the form from CL" is used at 5742,5747 and the canonicalization is 5741, neither cited
ibm-pc:call:0x21/0x71/0x60	13	over	5736-5740 show the quotes and the strip; "before canonicalizing" needs the DOS_Canonicalize call at 5741, not cited
ibm-pc:call:0x21/0x73	1	over	3957 gives DRIVE LOCKING AND FLUSHING; "selected by AL" is 3963 (true around: rbil61:INTERRUP.H 3963)
ibm-pc:call:0x21/0x73	8	over	3405-3408 show the last else only; that AL=1 reaches it is the if-chain at 3279-3404, not cited
ibm-pc:call:0x21/0x73	9	over	3276-3278 show the refusal; "before any subfunction runs" needs the chain that follows at 3279, not cited
ibm-pc:call:0x21/0x73/0x00	1	over	3957 gives DRIVE LOCKING AND FLUSHING only; "get a drive flag" is 3964 and "AL=0" is 3963 (true around: rbil61:INTERRUP.H 3963-3964)
ibm-pc:call:0x21/0x73/0x00	8	over	3405-3408 show the else; "AL=1 has no branch" needs the chain at 3279-3404, not cited
ibm-pc:call:0x21/0x73/0x02	1	over	3981 gives FAT32 - Get_ExtDPB - GET EXTENDED DPB; "AX=7302h" is 3982 and "of a drive" is 3983 (true around: rbil61:INTERRUP.H 3982-3983)
ibm-pc:call:0x21/0x73/0x02	8	over	3300 shows the CX >= 0x3F test; "otherwise answers error 0x18h" is the else at 3347-3349 and the fixed record is written at 3311-3337, neither cited
ibm-pc:call:0x21/0x73/0x02	9	over	3327 shows the 0xFFFFFFFF store; "no signature is read" needs the whole block 3284-3350 (no reg_si), not cited
ibm-pc:call:0x21/0x73/0x03	1	over	4037 gives FAT32 - GET EXTENDED FREE SPACE ON DRIVE; "AX=7303h" is 4038 (true around: rbil61:INTERRUP.H 4038)
ibm-pc:call:0x21/0x73/0x03	13	over	3355-3361 uppercase the letter and store it in DL; "before the free-space query" needs DOS_GetFreeDiskSpace32 at 3371, not cited
ibm-pc:call:0x21/0x73/0x05	1	over	4130 gives FAT32 - EXTENDED ABSOLUTE DISK READ/WRITE; "AX=7305h" is 4131 and "CX=FFFFh" is 4132 (true around: rbil61:INTERRUP.H 4131-4132)
ibm-pc:call:0x21/0x73/0x05	9	over	3397 shows reg_al=reg_dl-1 with no refusal; "the disk handler decides what that drive is" needs the calls at 3399 and 3401, not cited
```

Two patterns behind most `over` verdicts: a title row whose sentence carries details from the adjacent lines (the fix is a wider quote), and a note that ends in a clause ("before the call", "returns its result", "the terminate branch") whose line lies outside the quote. The `agrees-no` closures split into four shapes: a call into a shared entry with no effect in that entry's body cited (`DOS_MakeDir`, `DOS_RemoveDir`, `DOS_ChangeDir`, `DOS_UnlinkFile`), a call into an engine callee that no line establishes (`DOS_SetFileAttr`, `DOS_Rename`, `DOS_OpenFileExtended`), a row with two halves whose closure shows one (`*`/`*.*`, DS:DX for BH=0 only), and a value whose meaning lives in an uncited callee (`CX = c`). The single `wrong` is a closure saying a store belongs to the long-file-name find call in the entry that *is* that call.