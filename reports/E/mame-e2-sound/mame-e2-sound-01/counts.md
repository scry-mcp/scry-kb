# Counts, slice mame-e2-sound-01 (pokey)

Entries of the list: 29 keys, all of them registers of the POKEY at D200-D20F, each
listed once for write and once for read where both directions exist.

Written: 15 entries, covering all 29 keys.

- `pokey:register:0x00..0x07:write` covers the eight listed write keys 0x00 to 0x07
  (AUDF1, AUDC1, AUDF2, AUDC2, AUDF3, AUDC3, AUDF4, AUDC4): the document describes them
  as one bank, and the range is exactly those eight addresses.
- `pokey:register:0x00..0x07:read` covers the eight listed read keys 0x00 to 0x07
  (POT0 to POT7): the document gives them one description, D200-D207.
- The other thirteen entries are one per key: 0x08 write (AUDCTL), 0x08 read (ALLPOT),
  0x09 write (STIMER), 0x09 read (KBCODE), 0x0A write (SKRES), 0x0A read (RANDOM),
  0x0B write (POTGO), 0x0D write (SEROUT), 0x0D read (SERIN), 0x0E write (IRQEN),
  0x0E read (IRQST), 0x0F write (SKCTL), 0x0F read (SKSTAT).

`merged.tsv` carries no line: every merged listed key lies inside its covering entry's
range, which the mandate says needs no line.

Rows: doc 85, mame 38. Notes by `vs`: place 15, extra 19, differs 3, absent 1.
Verdict closures: agrees 30, over 22 doc rows. The `differs` notes stand on the POTGO
write's two rows (the scan runs only while SKCTL's low two bits are set, and a read before
the mark returns the running counter) and on the IRQEN write (the transmission-finished
status bit stays pending after it is disabled). One `absent` note covers the capacitor dump
transistors the POTGO write turns off and on, which MAME does not model.
Doc rows with no verdict owed (subject `is`): 59.

Callees added, none changed: `LOG_SOUND`, `LOG_TIMER`, `LOG_RAND`, `LOG_IRQ`, `LOG_SERIN`,
`LOG_SEROUT` (none:macro); `audc2str`, `audctl2str` (none:log); `reset_channel`,
`pokey_potgo`, `write_internal`, `sync_pot` (open); `m_irq_w_cb`, `m_oclk_w_cb`,
`m_sod_w_cb` (writes); `m_allpot_r_cb`, `m_pot_r_cb` (none:accessor). The header's `engine`
gained `adjust`, `synchronize`, `scheduler` and `timer_expired_delegate`.

Documents:

- Found and added: `Atari-400-800-Technical-Reference-Notes.raw.txt`, the Atari CO16555
  Technical Reference Notes of 1982 (Operating System User's Manual, source listing and
  Hardware Manual), bitsavers copy, OCR text layer, captured with pdftotext -raw. Its
  third section is the Hardware Manual MAME's own header cites ("paddle (a/d conversion)
  details from the Atari 400/800 Hardware Manual"), and its pages III.12 to III.22 hold
  every register this dictionary covers. Added to the lane's
  `pkg/knowledge_index/datasheets.json`.
- Missing: none. NEEDS-OCR: none. The capture is OCR and the register tables come out
  readable; where a bit label was separated from its description by the OCR, the page
  images settled it (the SKCTL bit assignment, the AUDC force-output row, the AUDCTL
  frequency table).
