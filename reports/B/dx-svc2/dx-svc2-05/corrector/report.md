The corrections are applied and both dictionaries check clean. Final report:

```
SLICE dx-svc2-05 (lane dx-svc2), dictionaries xms and int67.

FIXED 11
  xms   0x43/0x00  agrees dosbox-x 2  -> added the #define at xms.cpp 44 as the entry's emulator
        region and closed it agrees on row 2, so the BCD value 0300h is cited beside 500.
  xms   0x43/0x01  row 6 (over)       -> sentence conditioned on the HMA existing and being free;
        quote widened to 505-510 + 511-519 (and 73).
  xms   0x43/0x08  agrees dosbox-x 3 and 4 -> unfollowed over 579 (XMS_QueryFreeMemory, engine),
        as entry 0x43/0x88 closes the same call; the caps at 580-581 stay the extra note row 8.
  xms   0x43/0x0E  agrees dosbox-x 6  -> unfollowed over 617 (XMS_GetHandleInformation, engine);
        618 stays the extra note row 9.
  xms   0x43/0x10  agrees dosbox-x 5  -> agrees removed; new differs note row 12 cites 636,
        647-649, 654: failure stores give DX 0 or the largest free block, success never writes DX.
  xms   0x43/0x89  unfollowed 2       -> agrees over 588 (hands reg_edx to XMS_AllocateMemory).
  xms   0x43/0x8E  unfollowed 2       -> agrees over 684 (hands reg_dx to the helper).
  xms   0x43/0x8F  unfollowed 3       -> agrees over 621 (hands reg_ebx to XMS_ResizeMemory).
  int67 0x67/DE/01 row 9 (wrong)      -> sentence now: the identity map covers the first MB except
        its last 4K page, which entry FFh maps to page 110h.
  int67 0x67/DE/01 row 12 (over)      -> added ems.cpp 1256 beside 2048, so the returned half is cited.

KEPT 8
  0x67/DE/01 agrees 4, 0x67/DE/02 agrees 2, 0x67/DE/03 agrees 2, 0x67/DE/05 agrees 3,
  0x67/DE/0A agrees 2, 0x67/DE/0B agrees 5: the failure store is ems.cpp 1197, but it lies in the
  parent case 0xDE and is no item of these entries' regions; `rows check` refuses the agrees
  ("its lines hold no effect, only no listed item"). The refusal is documented by entry
  ibm-pc:call:0x67/0xDE rows 2 and 5 (ems.cpp 1194-1198, 1197).
  0x67/DE/05 unfollowed 2: an agrees over 1279 is refused because cover does not read reg_edx as a
  register handed to a call (no input item); MEM_ReleasePages is engine, the call the behaviour
  goes through.
  0x67/DE/0C unfollowed 2: an agrees over the ESI reads 1331-1337 is refused (reg_esi is no input
  to cover either, and the mem_read* calls are none:accessor); the values read there go to
  CPU_SET_CRX (engine) at 1348-1349, which the unfollowed cites.

CHECK
  xms.json    exit 0  (TOTAL entries 22, items 370, open 0, faults 0)
  int67.json  exit 0  (TOTAL entries 44, items 1353, open 0, faults 0)
  outputs in corrector/check-xms.txt and corrector/check-int67.txt.

ALSO CHANGED
  none: no row the reader did not refute was rewritten. The second pass over the remaining
  agrees, unfollowed and negations of the slice found no further instance of the three slips
  (engine-filled register cited as agrees, unfollowed over an input line, one-half citation of a
  two-half row) beyond those the reader named.

QUESTIONS
  1. cover's register pattern (src/scry_core/knowledge/cover.py, REGISTER) has no 32-bit form, so
     the line that hands reg_edx or reg_esi to a call yields no `input` item. A reader therefore
     demands an agrees for an `in EDX`/`in ESI` row that `rows check` refuses. It blocks
     0x67/DE/05 row 2 and 0x67/DE/0C row 2.
  2. A child entry's doc row whose failure half is answered by the handler's shared guard has no
     verdict class: the guard's store is not an item of the child's region, and a verdict may cite
     only the entry's items. It blocks 0x67/DE/01 row 4 (and the five sibling AH rows).

Files: corrections.tsv in corrector/; review-xms.txt and review-int67.txt regenerated in the
slice folder.
```