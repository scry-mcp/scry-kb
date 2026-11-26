SLICE dx-g9-kbc8042-01 (dictionary kbc8042): read the 28 entries of `reader-entries.tsv`, 92 rows (61 `doc` rows and 31 emulator notes) and 15 closures (14 `agrees`, 1 `unfollowed`), 106 verdicts.

Every quoted line was read at its pin myself (DOSBox-X `2a43c7335efd91f87bf5582245abdd5b3f18d5d4` via `git show`, the `PS2-HITR.raw.txt` capture, `rbil61`'s `PORTS.A`); all quoted spans give their digests, so the candidate file's lines were not relied on.

Verdicts: ok 100, over 2, vs 2, wrong 1, agrees-no 1.

Lines that are not `ok`:

```
kbc8042  kbc8042:register:0x64  4                    over       9458-9459 conditions bit 5 on bit 0 too: 'When this bit and bit O are set to 1, auxiliary device data is in the output buffer'
kbc8042  kbc8042:register:0x64  105                  vs         9485-9490 already say bit 0 is set when the controller places data and returns to 0 when 0060 is read: that is the subject, so extra is the wrong class
kbc8042  kbc8042:register:0xAD  agrees dosbox-x 2    agrees-no  816-818 store keyb.active=false only; write_p60 (579-634) never tests it and KEYBOARD_AddBuffer schedules the transfer, so keyboard commands are still answered while disabled; the send side is gated only at 1891
kbc8042  kbc8042:register:0xD1  101                  over       the reset is conditional on allow_keyb_reset (669), else only a warning is logged; default true at 566 (true around: src/hardware/keyboard.cpp:566)
kbc8042  kbc8042:register:0xF0  101                  vs         against row 2 the emulator agrees, since bit 0 clear resets (850-853); the departure, that other bits pulse nothing, is row 1's subject, and row 1 is an is row
kbc8042  kbc8042:register:0xED  102                  wrong      sdlmain.cpp:2629 '(void)led_state;//POSSIBLY UNUSED' and the commented WinSetKeyToggleState calls at 2632-2634: the host shows nothing, so the LED state is not shown on its indicators
```

Files written, all inside the reader folder: `reader.tsv`, `times.tsv`, plus the working notes `verify.py`, `write_reader.py` and `sources.txt`. Nothing else was edited.