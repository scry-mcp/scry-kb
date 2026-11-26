SLICE dx-int10-01 (dictionary int10, 28 entries read)

Rows read: 235. Closures read: 104 (the `agrees` and `unfollowed` verdict closures). The other closures (key, see-also, version, layout, preamble, parent, build) I only skimmed, and none looked misclassified.

Verdicts, 339 in all:
- ok: 290
- over: 45
- agrees-no: 4
- wrong, vs, party, unfollowed-no, unreadable: 0

The `reader.tsv` and `times.tsv` files are in `reader/`.

Two judgement calls apply to the lists below:
- Every `unfollowed` closure that only hands a register to a callee is `ok`, because the lines show no more than the hand-off. I first marked the 0x00 row 2 hand-off `unfollowed-no`, then reverted it to `ok` to stay consistent with the rest.
- Every `over` on a `place` row (`P`) is the same pattern: the sentence says "by its case 0xNN" but the quoted lines do not include the `case` label. The fix is to widen the quote to the label line.

The lines that are not `ok` follow, written as `entry row: verdict, evidence`.

**0x00, 0x01**
- 0x00 P: over, `case 0x00` not quoted (true around: `int10.cpp:75`).
- 0x00 row 8: over, "text overlay" is not in the lines; only the `INT10_SetDOSVModeVtext` calls are shown.
- 0x00 row 9: over, "J-3100 style machine, a CGA 4 colour display" is not in the lines; only `J3_IsCga4Dcga()` is shown (true around: `src/ints/int_dosv.cpp:2724-2727`).
- 0x01 row 12: over, it omits conditions the lines show. The first test needs line 1216, the skip at 1229 needs line 1227, and 1229 also masks bit 7 and CL.

**0x02 to 0x05**
- 0x02 P: over (true around: `int10.cpp:130`).
- 0x03 P: over (true around: `int10.cpp:133`).
- 0x03 agrees 5: agrees-no. Line 137 only loads CX from the `BIOSMEM_CURSOR_TYPE` word; that CH is the start line and CL the end is not in the lines (true around: `int10_char.cpp:1213`).
- 0x04 rows 3, 4, 5, 6: over, "When triggered" is not in lines 2139 to 2142. It is true by indentation under 01h (true around: `INTERRUP.A:2136-2142`).
- 0x04 P: over (true around: `int10.cpp:139`).
- 0x05 P: over (true around: `int10.cpp:143`).

**0x05/0x80 to 0x05/0x83**
- 0x05/0x80, 0x81, 0x82 and 0x83 P: over, the labels are not quoted (true around: `int10.cpp:147`, 151, 154, 157).
- 0x05/0x81, 0x82 and 0x83 agrees 2: agrees-no. The cited line (152, 155 or 158) only changes the local `crtcpu`; the port 0x3DF write at 166-167 and the case label are not cited.

**0x06 to 0x0A**
- 0x06 P: over (true around: `int10.cpp:171`).
- 0x07 P: over (true around: `int10.cpp:174`).
- 0x08 P: over (true around: `int10.cpp:177`).
- 0x09 P: over, the argument name "showattr" and the case label are not in the lines (true around: `int10.h:223`).
- 0x0A P: over, same cause (true around: `int10.cpp:185`, `int10.h:223`).

**0x0B**
- 0x0B rows 1 to 8: over. The "with BH=00h" and "BH=01h" conditions, and what BH selects, come from the section headers and title (2321, 2322, 2328, 2329), which are not quoted (true around: `INTERRUP.A:2321-2335`).
- 0x0B P: over. The calls at 191 and 194-195, the default arm and the case label are not quoted (true around: `int10.cpp:188-196`).
- 0x0B row 10: over. "Any BH other than 0x00" needs line 190 beside the default at 194-195 (true around: `int10.cpp:189-195`).

**0x0C to 0x0F**
- 0x0C P: over (true around: `int10.cpp:199`).
- 0x0D P: over (true around: `int10.cpp:202`).
- 0x0E P: over (true around: `int10.cpp:205`).
- 0x0F P: over (true around: `int10.cpp:213`).

**0x10 sub-functions**
- 0x10/0x00, 0x01, 0x02, 0x03, 0x07, 0x08 and 0x09 P: over, the labels for case 0x10 and the subfunction are not quoted (true around: `int10.cpp:219` plus 234, 240, 243, 249, 255, 258 and 261).
- 0x10/0x07 row 4: over. BH is not named in lines 188-195; the link `*val` to BH is line 256 (true around: `int10.cpp:256`).

**0x10 (parent entry)**
- 0x10 P: over (true around: `int10.cpp:219`).
- 0x10 row 1: over. "AL picks the function" needs the switch at line 233, outside the row's lines 220-231 (true around: `int10.cpp:233`).