SLICE dx-bios, slice dx-bios-04

Rows read: 256 (int16 42, int1a 214). Closures read: 39 (agrees 38 in int1a, 1 in int16). Verdicts, rows and closures together: ok 266, over 19, agrees-no 9, vs 1. Verdicts are in `reader/reader.tsv`, times in `reader/times.tsv`.

Every line that is not `ok`:

```
int16	ibm-pc:call:0x16/0x51	1	over	Kana lock is not in 1049-1050, which give the title and AH only (true around: rbil61:INTERRUP.D 1052)
int16	ibm-pc:call:0x16/0xDB	3	over	1533 reads "// reg_ax = 8000;", no h suffix; the not-compiled half is shown
int1a	ibm-pc:call:0x1A/0x00	9	over	3110 shows only ticks>>16 into reg_cx; 0040:006C and the 32-bit count are at 3107 and include/bios.h:94
int1a	ibm-pc:call:0x1A/0x00	11	vs	5775 states AL is the midnight flag and 5781 states the flag is cleared, so the subject is spoken of and is not an extra
int1a	ibm-pc:call:0x1A/0x01	6	over	3115 shows the mem_writed of CX:DX; 0040:006C is the constant at include/bios.h:94, not in the line
int1a	ibm-pc:call:0x1A/0x02	12	over	3118-3119 give InitRtc and RtcUpdateDone; the write of CMOS 0Bh is at 3099, not in the cited lines
int1a	ibm-pc:call:0x1A/0x02	agrees dosbox-x 4	agrees-no	row says hour (BCD); 3120 shows the CMOS read only, the BCD comes from InitRtc at 3118/3099, not cited
int1a	ibm-pc:call:0x1A/0x02	agrees dosbox-x 5	agrees-no	row says minutes (BCD); 3121 shows the CMOS read only, BCD from InitRtc at 3118/3099
int1a	ibm-pc:call:0x1A/0x02	agrees dosbox-x 6	agrees-no	row says seconds (BCD); 3122 shows the CMOS read only, BCD from InitRtc at 3118/3099
int1a	ibm-pc:call:0x1A/0x04	agrees dosbox-x 4	agrees-no	row says century (BCD); 3148 shows the CMOS read only, BCD from InitRtc at 3146
int1a	ibm-pc:call:0x1A/0x04	agrees dosbox-x 5	agrees-no	row says year (BCD); 3149 shows the CMOS read only, BCD from InitRtc at 3146
int1a	ibm-pc:call:0x1A/0x04	agrees dosbox-x 6	agrees-no	row says month (BCD); 3150 shows the CMOS read only, BCD from InitRtc at 3146
int1a	ibm-pc:call:0x1A/0x04	agrees dosbox-x 7	agrees-no	row says day (BCD); 3151 shows the CMOS read only, BCD from InitRtc at 3146
int1a	ibm-pc:call:0x1A/0xB1/0x02	3	over	54-55 give the codes and only 00h successful; the 83h and 86h meanings are the table at INTERRUP.E 26-30
int1a	ibm-pc:call:0x1A/0xB1/0x02	agrees dosbox-x 3	agrees-no	cites 3219 only, the 00h half; the 86h store is at 3224 and 83h is never produced
int1a	ibm-pc:call:0x1A/0xB1/0x03	agrees dosbox-x 3	agrees-no	cites 3250 only, the 00h half; the 86h store is at 3255
int1a	ibm-pc:call:0x1A/0xB1/0x08	4	over	2478 gives only the codes (00h,87h); 00h successful and 87h bad register number are the table at INTERRUP.E 26 and 30
int1a	ibm-pc:call:0x1A/0xB1/0x08	13	over	3263 shows SCF(false); the masking of DI is at 3261-3262, not in the cited line
int1a	ibm-pc:call:0x1A/0xB1/0x08	14	over	3264 shows the store; that the case always stores and never 87h is the whole body 3260-3265
int1a	ibm-pc:call:0x1A/0xB1/0x09	4	over	2497 gives only the codes (00h,87h); the meanings are the table at INTERRUP.E 26 and 30
int1a	ibm-pc:call:0x1A/0xB1/0x09	13	over	3269 shows SCF(false); the masking of DI is at 3267-3268, not in the cited line
int1a	ibm-pc:call:0x1A/0xB1/0x09	14	over	3270 shows the store; always and never 87h is the whole body 3266-3271
int1a	ibm-pc:call:0x1A/0xB1/0x0A	4	over	2516 gives only the codes (00h,87h); the meanings are the table at INTERRUP.E 26 and 30
int1a	ibm-pc:call:0x1A/0xB1/0x0A	13	over	3275 shows SCF(false); the masking of DI is at 3273-3274, not in the cited line
int1a	ibm-pc:call:0x1A/0xB1/0x0A	14	over	3276 shows the store; always and never 87h is the whole body 3272-3277
int1a	ibm-pc:call:0x1A/0xB1/0x0B	3	over	8842 gives only the codes (00h,87h); the meanings are the table at INTERRUP.E 26 and 30
int1a	ibm-pc:call:0x1A/0xB1/0x0B	10	over	3281 shows SCF(false); the masking of DI is at 3279-3280, not in the cited line
int1a	ibm-pc:call:0x1A/0xB1/0x0B	11	over	3282 shows the store; always and never 87h is the whole body 3278-3283
int1a	ibm-pc:call:0x1A/0x81	9	over	2862 and 10497 show the stores; the initialisation and BIOS-post contexts are around them, 2858-2865 and 10490-10500
```

Checks run: source read at `/Users/marcos/Code/dosbox-x-presence` (src/ints/bios.cpp 3015-3315, src/ints/bios_keyboard.cpp 1310-1600, src/ints/int_dosv.cpp 2655-2702, src/hardware/pci_bus.cpp 350-400 and 544-547, include/bios.h 94-95) and the list at `~/.local/state/scry/sources/rbil61` (INTERRUP.D, INTERRUP.E 1-67). The counting of rows and closures was checked with `awk -F'\t' 'NF!=5'` (no bad field) and per-entry counts against the review's printed rows.