SLICE: core-board1-02 (dictionaries `am9517a-device` and `am9517a`).

FIXED: 12. Each one is a row the reader marked as not `ok`, and each one is listed in `corrector/corrections.tsv`.
- `am9517a-device`
  - DOSBox-X 201: the sentence no longer names `DMA_Reset`. It says only what the cited constructors show.
  - DOSBox-X 216: it now shows a real difference from row 25. `Write` counts and advances without writing memory, but `Read` returns 0 for a channel not in Read mode. The counting line (613-616) and `Read`'s header (442) are now quoted.
  - DOSBox-X 205: I dropped "or their EOP".
  - DOSBox-X 215: `extra` became `differs`, naming row 10.
  - MAME 104: I dropped the state labels S11 and S21.
  - Rows 23, 24 and 28 were each split into two halves, as the reader's `agrees-no` complaints asked.
    - Row 23 is now 23 (MEMW) and 23b (IOR). DOSBox-X's I/O half is a new `differs` note, 217.
    - Row 24 is now 24 (MEMR) and 24b (IOW). DOSBox-X's I/O half is a new `differs` note, 218.
    - Row 28 is now 28 (read half, channel 0) and 28c (write half, channel 1). MAME now cites lines 699, 719, 278 and 300. DOSBox-X has a new `absent` note, 219, for 28c.
- `am9517a`
  - `0x00..0x07` MAME 101: it is now a `differs` on row 3, with a twin `differs` 102 on row 8. The MAME `agrees` of those two rows moved into the notes, because one row cannot hold two classes. Each sentence says both what agrees (successive bytes by `m_msb`) and what departs.
  - `0x08:read` MAME 101: `differs` on row 5, with the same treatment of the old `agrees`.
  - `0x0B:write` DOSBox-X 201: `differs` on row 1 (the 6-bit Mode register). The reader had low confidence on this one, because the bit table is an image.
  - `0x0E:write` doc row 1: it now says what lines 597-598 say, that clearing the mask bits of all four channels enables them.

KEPT: 0.

CHECK:
- `am9517a-device`: `rows check --partial` exit 0 (faults 0, open 0)
- `am9517a`: `rows check --partial` exit 0 (faults 0, open 0)
- `review-am9517a-device.txt` and `review-am9517a.txt` are regenerated in the slice folder.

ALSO CHANGED (no reader refuted these):
- Device MAME 102, plus the DOSBox-X notes 204 and 216: I added quotes (276-285 and 298 for 102, line 442 for 204 and 216). They name `dma_read`, `dma_write` and `DmaChannel::Read`, which none of their lines showed. This is the same slip the reader found in DOSBox-X 201. I found it by checking every emulator note for identifiers missing from its quoted lines.
- Device MAME row 24b: its `agrees` cites 312-318, not 316-318. The check refuses 316-318 because it holds no effect: the call through the indexed callback `m_out_iow_cb[...]` is not an item. This is the writer's own open question.

QUESTIONS:
- Nothing blocks the check. One judgement call is open: `0x0B:write` MAME 101 (a Mode write clears the channel's TC bit in Status) stays `extra`. Official lines 564-567 do speak of when TC bits are cleared, but they belong to the `0x08:read` entry, so no row in `0x0B:write` can be named in a `differs`. The reader marked it `ok`.