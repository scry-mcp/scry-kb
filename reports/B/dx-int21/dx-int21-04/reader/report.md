SLICE dx-int21-04

Rows read: 347. Closures read: 182 (all `agrees`/`unfollowed` verdicts of these 28 entries).

Verdicts, rows: ok 288, over 43, wrong 15, vs 1.
Verdicts, closures: ok 180, agrees-no 2.

Every line that is not `ok` (dictionary, entry id, row, verdict, evidence):

```
int21	ibm-pc:call:0x21/0x43	0	over	"of a named file" (true around: src/dos/dos.cpp 2335) and "a DOS 2 call" (no line gives the version) are not in 2328/2331
int21	ibm-pc:call:0x21/0x43	1	over	"other than 0 or 1" needs the cases at 2332 and 2345; true around: src/dos/dos.cpp 2331-2357
int21	ibm-pc:call:0x21/0x43/0x00	1	wrong	line 7206 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x43/0x00	7	over	2337 alone does not show "on success" (the if is 2335); true around: src/dos/dos.cpp 2335-2337; the list's own line 7211 is in the region shown
int21	ibm-pc:call:0x21/0x43/0x01	1	wrong	line 7223 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x44	0	over	"DOS 2+" and "BX gives the handle" are in no cited line (626 selects the branch, 627 holds handle=RealHandle(reg_bx)); true around: src/dos/dos_ioctl.cpp 627; no line gives the version
int21	ibm-pc:call:0x21/0x44	1	over	626 selects a branch, it does not say the answer comes from a handle; true around: src/dos/dos_ioctl.cpp 627 (handle=RealHandle(reg_bx))
int21	ibm-pc:call:0x21/0x44	2	over	646-649 log and DOS_SetError(FUNCTION_NUMBER_INVALID); the return of that code in AX is dos.cpp 2386, true around: src/dos/dos.cpp 2386
int21	ibm-pc:call:0x21/0x44/0x00	1	wrong	line 4 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x44/0x00	17	over	"answered first" is an order the quotes 2362-2382 do not show; true around: src/dos/dos.cpp 2361-2383
int21	ibm-pc:call:0x21/0x44/0x01	1	wrong	line 45 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x44/0x01	10	over	669-671 show DOSERR_DATA_INVALID, not its value 0x0D (include/dos_inc.h 458); "every" is carried by the whole body 669-671
int21	ibm-pc:call:0x21/0x44/0x01	86	over	676-678 show DOSERR_FUNCTION_NUMBER_INVALID, not its value 0x01 (include/dos_inc.h 446)
int21	ibm-pc:call:0x21/0x44/0x06	1	wrong	line 3523 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x44/0x06	13	vs	the note's own sentence names what happens instead (a file at its end reports EOF, 717): that is differs, not absent, on row 8
int21	ibm-pc:call:0x21/0x44/0x07	1	wrong	line 3542 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x44/0x08	1	wrong	line 3556 says "DOS 3.0+"; the sentence says "a DOS 3.0 call"
int21	ibm-pc:call:0x21/0x44/0x08	8	over	740-743 show DOSERR_FUNCTION_NUMBER_INVALID, not its value 0x01 (include/dos_inc.h 446); the rest is in 732-743
int21	ibm-pc:call:0x21/0x44/0x09	7	over	755 alone does not show "on success" (the case reaches it on both paths, 746-756); true around: src/dos/dos_ioctl.cpp 746-756
int21	ibm-pc:call:0x21/0x44/0x09	13	over	747 qualifies the 0x1000 with "drive >= 2"; the sentence gives it to any remote drive
int21	ibm-pc:call:0x21/0x44/0x09	14	over	"bit 9 is never set" needs the other assignment 0x1000 at 748, not cited; true around: src/dos/dos_ioctl.cpp 747-751
int21	ibm-pc:call:0x21/0x44/0x09	16	over	"never 0800h" needs the other assignment 0x1000 at 748, not cited; true around: src/dos/dos_ioctl.cpp 747-751
int21	ibm-pc:call:0x21/0x44/0x0A	8	over	"always 8000h" and "not the word stored in the SFT" rest on the whole case; true around: src/dos/dos_ioctl.cpp 757-760
int21	ibm-pc:call:0x21/0x44/0x0D	16	over	"which reads CL from the register itself" is the handler's 779-783 call, not its body; true around: src/dos/dos_ioctl.cpp 30-32 (switch (reg_cl))
int21	ibm-pc:call:0x21/0x44/0x0E	7	over	the sentence gives AL=0 for a drive with one logical drive, but 795-798 fail a removable drive instead; true around: src/dos/dos_ioctl.cpp 795-798
int21	ibm-pc:call:0x21/0x44/0x11	10	over	"comes through AX" is dos.cpp 2386 and the values 1 and 5 are include/dos_inc.h 446 and 450, none cited; true around: src/dos/dos.cpp 2385-2387 and include/dos_inc.h 446-450
int21	ibm-pc:call:0x21/0x45	1	wrong	line 5010 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x46	1	wrong	line 5023 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x46	10	over	2400 alone does not show "on success" (it is the if at 2399); true around: src/dos/dos.cpp 2399-2400
int21	ibm-pc:call:0x21/0x47	1	wrong	line 5036 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x48	1	wrong	line 5049 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x49	1	wrong	line 5066 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x4A	1	wrong	line 5080 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x4A	10	over	2446 stores `size`, "the returned size" is the &size of the call at 2441; true around: src/dos/dos.cpp 2441-2446
int21	ibm-pc:call:0x21/0x4A	11	over	2442 alone does not show "on success" (it is the if at 2441); true around: src/dos/dos.cpp 2441-2442
int21	ibm-pc:call:0x21/0x4B	25	over	"CX is never read" needs the whole case; true around: src/dos/dos.cpp 2451-2493
int21	ibm-pc:call:0x21/0x4B	27	over	"before" (the load at 2480) is outside the quote 2458-2471; true around: src/dos/dos.cpp 2458-2480
int21	ibm-pc:call:0x21/0x4C	1	wrong	line 6163 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x4C	4	over	"before closing anything" (the return at 118 precedes CloseFiles at 124) and "ends normally" (break at 2517) are outside the cited lines; true around: src/dos/dos_execute.cpp 118-124 and src/dos/dos.cpp 2516-2517
int21	ibm-pc:call:0x21/0x4C	6	over	the "unless the process is its own parent" clause is 6167, absent from the quote 6168-6169; true around: rbil61:INTERRUP.G 6167-6169
int21	ibm-pc:call:0x21/0x4C	10	over	125 alone does not say "with its files" (same if block at 123-126); true around: src/dos/dos_execute.cpp 123-126
int21	ibm-pc:call:0x21/0x4C	13	over	the lines show CPU_AutoDetermineMode, which the config sets (cpu.cpp 4144, 4235); "by the program" is in no cited line and not around the region
int21	ibm-pc:call:0x21/0x4C	14	over	2501 throws int(9000); "an internal exit" is not in the line, its meaning is the catch at dos.cpp 744-756; true around: src/dos/dos.cpp 744-756
int21	ibm-pc:call:0x21/0x4D	1	over	6180 says GET RETURN CODE only; no line of the region 6179-6203 says "of the last process that terminated"
int21	ibm-pc:call:0x21/0x4E	1	wrong	line 6205 says "DOS 2+"; the sentence says "a DOS 2 call"
int21	ibm-pc:call:0x21/0x4E	12	over	6220-6221 qualify it "without wildcards"; the sentence drops the condition
int21	ibm-pc:call:0x21/0x4E	18	over	6258 says "pointer to DTA???"; the sentence drops the source's hedge and states it as fact
int21	ibm-pc:call:0x21/0x4E	22	over	"whatever the version" is no cited line's claim; true around: src/dos/dos_files.cpp 940-983 (the branch holds no version test)
int21	ibm-pc:call:0x21/0x4E	23	over	"comes before the device check" needs the check at dos_files.cpp 990; true around: src/dos/dos_files.cpp 940-990
int21	ibm-pc:call:0x21/0x4E	25	over	1043 alone does not say which of its zeros is size, date or time; the signature is include/dos_inc.h 693; true around: include/dos_inc.h 693
int21	ibm-pc:call:0x21/0x4E	29	over	"when long names are off" is dos.cpp 2526 and 0x03/0x12 are include/dos_inc.h 448 and 464, none cited; true around: src/dos/dos.cpp 2526 and include/dos_inc.h 448-464
int21	ibm-pc:call:0x21/0x4E	31	over	"fails with 0x12" rests on DOSERR_NO_MORE_FILES whose value is include/dos_inc.h 464, not cited; true around: include/dos_inc.h 464
int21	ibm-pc:call:0x21/0x4E	34	over	503-511 set the long-name arrays; "before the DTA fields" is the clear at 512; true around: src/dos/dos_classes.cpp 503-512
int21	ibm-pc:call:0x21/0x4E	35	over	2533 alone does not show "on success" (the if is 2531); true around: src/dos/dos.cpp 2531-2533
int21	ibm-pc:call:0x21/0x4E	36	over	2526-2527 show only the error found and tested; the set and return are 2528-2529; true around: src/dos/dos.cpp 2526-2529
int21	ibm-pc:call:0x21/0x4E	37	over	2525 is the clear; "first" is an order the line does not show; true around: src/dos/dos.cpp 2525-2531
int21	ibm-pc:call:0x21/0x4E	38	over	531-542 show the copies and the comment; the padding write is 543-544; true around: src/dos/dos_classes.cpp 543-544
int21	ibm-pc:call:0x21/0x4E	39	over	512 clears the 11 bytes; "before the pattern is written" is 522-526; true around: src/dos/dos_classes.cpp 512-526
int21	ibm-pc:call:0x21/0x4E	agrees dosbox-x 16	agrees-no	515-526 write sdrive, sattr, spname and spext but show none of 00h/01h/0Ch; the struct is include/dos_inc.h 708-712
int21	ibm-pc:call:0x21/0x4E	agrees dosbox-x 20	agrees-no	543-548 write name, size, date, time and attr but show none of the offsets the row names; they are include/dos_inc.h 716-725
int21	ibm-pc:call:0x21/0x4F	8	over	2544 "on success" is not in the line (it sits in the if at 2541); true around: src/dos/dos.cpp 2541-2544
```

Files written: `reader/reader.tsv` (529 verdict lines) and `reader/times.tsv`. No other file was edited.