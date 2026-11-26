# Slice dx-g7-gus-01, dictionary gus

## Entries
- Written: 28 of 28.
  - Ports: 0x0200, 0x0206, 0x0208, 0x0209, 0x020B, 0x020F, 0x0300, 0x0301, 0x0302, 0x0303,
    0x0304, 0x0305, 0x0306, 0x0307, 0x0706, 0x010C..0x010F.
  - Emulator-only ports (no official line anywhere found): 0x020A, 0x020C, 0x020D, 0x020E.
  - GF1 voice registers: 0x00, 0x01, 0x02, 0x03, 0x04, 0x05, 0x06, 0x07.
- Not written: none.

## Rows
- doc: 70
- dosbox-x: 33 (30 extra, 2 absent, 1 place)
- mame: 0 (the dictionary declares dosbox-x only)
- quotes: 136; closures: 156.

## Verdicts
- agrees: 39 closures
- absent: 2 notes
- differs: 0
- place: 1 note
- unfollowed: 0

## Callees (added to `<dict folder>/callees.json`)
- writes: WriteWaveCtrl, WriteWaveFreq, WriteRampRate, WritePanPot, WriteRampCtrl, WritePort,
  dataWrite, addressWrite.
- none:accessor: GUS_EffectiveIRQStatus, GUS_EmulationIRQStatus, GUS_MidiIRQStatus,
  PIC_FullIndex, ReadPort, GetDMAChannel, SampleRate, PlaybackEnabled.
- engine: FillUp, UpdateVolumes, UpdateWaveRamp, SetFreq, GUS_CheckIRQ, GUS_StartDMA,
  GUS_StopDMA, GUS_Update_DMA_Event_transfer, GUS_EmulationEvent, GUS_MidiCheckIRQ,
  PIC_AddEvent, PIC_RemoveEvents, MIDI_RawOutByte, GUSReset, gus_max_map_codec,
  Register_Callback, SetIRQ, SetPlaybackDMA, SetMixerShim, AddSamples_s16, AddSilence,
  Generate, ExecuteGlobRegister, ExecuteReadRegister, Install, Uninstall.
- No decision that already existed was changed.

## Documents
- Found and added: `GUS-Lowlevel-Toolkit-222.raw.txt`, Advanced Gravis UltraSound Lowlevel
  ToolKit revision 2.22 (1994), from the SDK archive `gusdk-222` on archive.org; capture made
  with `textutil -convert html` + `pandoc -t plain` from `ULTRAWRD.DOC`; the PDF beside it is
  the same text rendered by `cupsfilter`, because the maker shipped the tool kit as a Word 2.0
  document and no PDF of it exists.
- Added to `pkg/knowledge_index/datasheets.json`.
- Missing, not needed: the CS4231's own Crystal datasheet (the tool kit defers to it for the
  codec's register map; the four codec ports are documented in the tool kit's port map).
- NEEDS-OCR: none.
