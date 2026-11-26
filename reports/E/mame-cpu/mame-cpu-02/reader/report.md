SLICE mame-cpu-02. Files: `/Users/marcos/.local/state/scry/kb-groups/lanes/mame-cpu/mame-cpu-02/reader/reader.tsv` and `times.tsv`.

**Read:** 22 entries (10 of `m68000-vectors`, 7 of `m6809-vectors`, 5 of `v30-vectors`). That is 171 rows and 55 `agrees` closures. Closures of kind key, layout, log or parent were not judged separately. The one `parent` closure, on the 6809 reset entry, is held by the NMI entry's `agrees` row 9, so it stands.

**Verdicts, over all 226 lines:**

| Verdict | Count |
|---|---|
| ok | 222 |
| over | 3 |
| vs | 1 |
| wrong, party, agrees-no, unfollowed-no, unreadable | 0 |

**Lines that are not `ok`:**
- `v30-vectors v30:vector:0 101`: **over.** The quote is only the bare `nec_interrupt(NEC_DIVIDE_VECTOR, BRK)` calls (`necinstr.hxx` 756, `necmacro.h` 182, 197, 212, 227). The words "zero-divisor branch" and "overflow tests" are not in them. True around: `necinstr.hxx:750-756` and `necmacro.h:181-182,196-197,211-212,226-227`.
- `v30-vectors v30:vector:0 102`: **over.** `nec.cpp` 330-331 and `necpriv.ipp` 119-120 show the flag stores and the shifts, but no line names `nec_interrupt`, `CompressFlags` or the PSW. True around: `nec.cpp:325-331` and `necpriv.ipp:118-120`.
- `v30-vectors v30:vector:1 102`: **over.** Same sentence and same gap as the previous line, with lines `nec.cpp` 330 and `necpriv.ipp` 119. True around: `nec.cpp:325-331` and `necpriv.ipp:118-121`.
- `m6809-vectors m6809:vector:0xFFF6 105`: **vs**, low confidence. The sentence is right (`base6x09.lst` 21-25, and `m6809.h` 277 returns false). But official lines 2781 ("Clear E (subset state is saved)") and 2793-2795 (FIRQ entered with the entire state saved) speak of whether FIRQ saves the entire state, so `extra` is the wrong class. The hook is dead in this device, which is why I am not sure.

**Judgement calls that I left as `ok`:**
- The V30 row 7 `agrees` for NMI stores only `m_halted = 0`. That `m_halted` is the HLT state is true around `necinstr.hxx:739` and `nec.cpp:635-640`.
- The 6809 reset doc row 3 reads "0016" as hexadecimal 00. The sentence says it is a reading.

**What was checked:**
- The 68000 TRAP #6 to #15 entries are identical except for the digit. I checked the hex values `0x98` to `0xBC` and the opcodes `0x4E46` to `0x4E4F` by arithmetic.
- No check was run beyond reading the quotes and the surrounding source. `times.tsv` holds the start and end of this read.