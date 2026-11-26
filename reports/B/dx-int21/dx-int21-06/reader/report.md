SLICE done. Files written: `reader.tsv` (295 verdict rows) and `times.tsv` in `/Users/marcos/.local/state/scry/kb-groups/lanes/dx-int21/dx-int21-06/reader/`.

**SLICE** dx-int21-06
**Rows read:** 251
**Closures read:** 44
**Verdicts:** ok 289, over 2, wrong 1, vs 1, agrees-no 2

Not `ok`:

```
int21	ibm-pc:call:0x21/0x6A	1	over	line 2969 reads 'INT 21 U - DOS 4.0+ - COMMIT FILE'; 'internal' is not in the line (2877 and 2980 say it explicitly)
int21	ibm-pc:call:0x21/0x69	14	wrong	line 3168 sets reg_ch=0x08 (CH) while CL holds the IOCTL function (3159/3163), so CX becomes 0x0866/0x0846, not 0x08 as the sentence says
int21	ibm-pc:call:0x21/0x6F	19	vs	the cited body does exactly row 8's third clause (3199-3201: AL=00h, CF, ES:BX and buffer unchanged), so the differs shows no difference; agrees over that clause
int21	ibm-pc:call:0x21/0x65	15	over	cited 2929-2933 show DOS_SetError(DOSERR_FUNCTION_NUMBER_INVALID) and CALLBACK_SCF(true), not the value 0x0001 nor the store (true around: src/dos/dos.cpp:396-397 and include/dos_system.h:35)
int21	ibm-pc:call:0x21/0x65/0x21	agrees dosbox-x 2	agrees-no	cites 3012 and 3020-3022, which work on the local data; DS:DX is set at 3011 (data = SegPhys(ds) + reg_dx), not cited
int21	ibm-pc:call:0x21/0x65/0x22	agrees dosbox-x 2	agrees-no	cites 3013 and 3020-3022, which work on the local data; DS:DX is set at 3011 (data = SegPhys(ds) + reg_dx), not cited
```