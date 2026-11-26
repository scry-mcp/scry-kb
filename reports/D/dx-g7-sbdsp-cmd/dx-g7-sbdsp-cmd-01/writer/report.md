Done. The dictionary passes the check and the closing files are in my slice's folder.

```
SLICE
  dx-g7-sbdsp-cmd-01, lane dx-g7-sbdsp-cmd, dictionary sblaster-commands (kind command,
  scope sblaster, emulator dosbox-x). 28 listed keys, 28 entries written, none merged.

WRITTEN
  28 entries: 0x04 0x05 0x08 0x0E 0x0F 0x10 0x14 0x15 0x17 0x1C 0x1F 0x24 0x2C 0x38
  0x40 0x41 0x42 0x48 0x74 0x75 0x76 0x77 0x7D 0x7F 0x90 0x91 0x98 0x99.
  75 doc rows, 43 dosbox-x rows (36 extra, 7 differs); 20 agrees, 22 unfollowed closures.

NOT WRITTEN
  none.

CHECK
  sblaster-commands.json: rows check --partial exit 0 (28 entries, 431 items, 0 open,
  0 faults; official lines 213, owned 213, owned by none 0).

DOCUMENTS
  Found and added to the lane's pkg/knowledge_index/datasheets.json: SBHWPG.raw.txt, the
  Creative Labs Sound Blaster series hardware programming guide (maker-guide, text layer),
  same capture and digests as lane dx-g7-sblaster. Nothing downloaded.
  No document exists for 0x04, 0x05, 0x08, 0x0E, 0x0F (SB16 ASP) or 0x15 (Waru): those six
  entries are source: emulator with searched listing mame-header, maker, bitsavers,
  archive-org and index, each with what it gave. No NEEDS-OCR.

OLD ENTRY WRONG
  No old dictionary exists for this key set, so nothing to contradict. The guide contradicts
  itself on command 91h: its title (line 2546) calls it an input command while its own See
  Also (line 2551) calls it output, which is what DOSBox-X does; the entry says both and
  marks the emulator as differs on the title.

QUESTIONS
  Rule believed wrong, with the row it blocks: entry 0x48 row 2, "The DSP generates an
  interrupt after transferring the block of data, the number of bytes to transfer less 1".
  The agrees can only cite the block-size store (sblaster.cpp 2204) because the IRQ is raised
  in SB_Info::SB_OnEndOfDMA (886-893), outside the entry's region; an agrees may not cite
  lines outside the region, and an unfollowed needs a call the case does not make. So a doc
  sentence whose emulator behaviour is real but implemented outside the entry has no correct
  verdict: it is either an agrees that cites less than its row says (the case here) or a
  false note. The same shape will bite every command whose effect is in the card's shared
  engine.

CALLEES
  Added to pkg/knowledge_rows/callees.json, none changed: ESSreg, DSP_SB2_ABOVE,
  DSP_SB201_ABOVE, DSP_SB16_ONLY as none:macro; DSP_ChangeMode, DSP_PrepareDMA_Old,
  DSP_ChangeRate, DSP_AddData, DSP_FlushData, MIDI_RawOutByte, ESSUpdateFilterFromSB,
  updateSoundBlasterFilter, SetFreq, AddSamples_m8, FillUp, sb16asp_write_current_RAM_byte,
  sb16asp_next_RAM_byte, sb16asp_read_current_RAM_byte, DSP_RateLimitedFinalTC_Old,
  DSP_RateLimitedFinalSB16Freq_New as engine.
```