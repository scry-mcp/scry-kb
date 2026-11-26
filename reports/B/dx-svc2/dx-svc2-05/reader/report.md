SLICE dx-svc2-05 (lane dx-svc2): dictionaries `xms` and `int67`, 34 entries.

Rows read: 235 (xms 143, int67 92)
Closures read: 100 (`agrees` and `unfollowed`, xms 69, int67 31)
Verdicts: ok 316, agrees-no 11, unfollowed-no 5, over 2, wrong 1

Every line that is not `ok`:

```
xms	ibm-pc:call:0x43/0x00	agrees dosbox-x 2	agrees-no	500 stores XMS_VERSION; the BCD split (AH major, AL minor) is the value 0300h at xms.cpp 44, not cited
xms	ibm-pc:call:0x43/0x01	6	over	511-519 show the minimum test only; the FFFFh case is in no cited line, and 505-506 refuse first when the HMA is in use, so "any DX at or above it takes the HMA" holds only when it is free (true around: xms.cpp 504-525)
xms	ibm-pc:call:0x43/0x08	agrees dosbox-x 3	agrees-no	579-580 store only the cap; EAX is filled by XMS_QueryFreeMemory, an engine the table leaves unfollowed (the same call at 0x43/0x88 row 2 is closed unfollowed)
xms	ibm-pc:call:0x43/0x08	agrees dosbox-x 4	agrees-no	579 and 581 store only the cap; EDX is filled by XMS_QueryFreeMemory, the engine 0x43/0x88 row 5 leaves unfollowed
xms	ibm-pc:call:0x43/0x0E	agrees dosbox-x 6	agrees-no	618 only masks EDX; the block size is written by XMS_GetHandleInformation, the engine rows 4 and 5 are unfollowed for
xms	ibm-pc:call:0x43/0x10	agrees dosbox-x 5	agrees-no	636 and 654 are both failure paths; the success path at 647-649 never writes reg_dx, so the "actual size on success" half is not cited (DX keeps the requested size, which DOS_AllocateMemory allocates exactly)
xms	ibm-pc:call:0x43/0x89	unfollowed dosbox-x 2	unfollowed-no	588 hands reg_edx to XMS_AllocateMemory, an input for this `in EDX` row; entry 0x43/0x09 closes the same line agrees
xms	ibm-pc:call:0x43/0x8E	unfollowed dosbox-x 2	unfollowed-no	684 passes reg_dx as the handle, an input for the `in DX` row
xms	ibm-pc:call:0x43/0x8F	unfollowed dosbox-x 3	unfollowed-no	621 passes reg_ebx as the new size, an input for the `in EBX` row
int67	ibm-pc:call:0x67/0xDE/0x01	9	wrong	1225 maps the last of the 256 entries (ct=0xff) to (ct-0xff)*0x10+0x1100 = page 0x110, physical 0x110000; only 255 entries are identity, not the whole first megabyte
int67	ibm-pc:call:0x67/0xDE/0x01	12	over	2048 only stores the callback in vcpi.pm_interface; the "returned" part is reg_ebx=(vcpi.pm_interface&0xffff) at ems.cpp 1256, not cited (true around: ems.cpp 1256)
int67	ibm-pc:call:0x67/0xDE/0x01	agrees dosbox-x 4	agrees-no	1257 is the success half only; the nonzero failure AH for DE01h is stored at ems.cpp 1197 (vcpi disabled), not cited
int67	ibm-pc:call:0x67/0xDE/0x02	agrees dosbox-x 2	agrees-no	the cited store is the success half; the nonzero failure AH is stored at ems.cpp 1197 when vcpi.enabled is false, not cited
int67	ibm-pc:call:0x67/0xDE/0x03	agrees dosbox-x 2	agrees-no	the cited store is the success half; the nonzero failure AH is stored at ems.cpp 1197 when vcpi.enabled is false, not cited
int67	ibm-pc:call:0x67/0xDE/0x05	unfollowed dosbox-x 2	unfollowed-no	1279 hands (reg_edx>>12) to MEM_ReleasePages, an input for the `in EDX` row
int67	ibm-pc:call:0x67/0xDE/0x05	agrees dosbox-x 3	agrees-no	the cited store 1280 is the success half; the nonzero failure AH is stored at ems.cpp 1197 when vcpi.enabled is false, not cited
int67	ibm-pc:call:0x67/0xDE/0x0A	agrees dosbox-x 2	agrees-no	the cited store is the success half; the nonzero failure AH is stored at ems.cpp 1197 when vcpi.enabled is false, not cited
int67	ibm-pc:call:0x67/0xDE/0x0B	agrees dosbox-x 5	agrees-no	the cited store 1323 is the success half; the nonzero failure AH is stored at ems.cpp 1197 when vcpi.enabled is false, not cited
int67	ibm-pc:call:0x67/0xDE/0x0C	unfollowed dosbox-x 2	unfollowed-no	1331-1337 read the register block at reg_esi (mem_readd(reg_esi), +4, +8, +0x0c, +0x0e, +0x10), an input for the `in ESI` row; the cited 1348-1349 are CPU_SET_CRX on CR0 and CR3 and touch no ESI
```

Files written, in `dx-svc2-05/reader/`: `reader.tsv` (335 lines, 5 columns) and `times.tsv`. No other file edited, no commit, no test, no other model.