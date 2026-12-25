# Which DOSBox-X device each port entry is

The record of how the `device` field of the server's `port` entries was decided, on 2026-12-25, and what backs it.

[`marks.tsv`](marks.tsv) has one line per entry: its id, its device or `none`, and the DOSBox-X lines that register the handler. The lines are of the DOSBox-X commit the rows cite (`scry_core/knowledge/shared.py`, `PINS`).

## Who wrote the marks

A local model (`qwen4-scry:35b-a3b-256k`) judged every entry from its rows and the source. 30 of them were a pilot, read line by line against the source: no wrong mark got past the comparison. Past the pilot, entries the comparison or a later reading put in doubt went back to the same model, which wrote the final mark. A reading after that sent back `ibm-pc:port:0x34C..0x34F`, the UltraMax, which the comparison could not see because it had no device.

The marks the session settled instead of the model:

| entry | mark | why |
|---|---|---|
| `ibm-pc:port:0xF0..0xFF` | `none` | the model kept `motherboard`; DOSBox-X registers handlers there on PC-98 alone, and nothing answers |
| `ibm-pc:port:0x388..0x38F` | `none` | the model kept `adlib` for the mc-soundmachine, a card DOSBox-X does not emulate, so the entry carries no device; the comparison cannot see this |

## The comparison

```sh
git -C <dosbox-x> archive <pin> src dosbox-x.reference.conf | tar -x -C <dir>
python3 harness/port_marks.py --source <dir>
```

```
port entries 247; in the marks 247; with a device 57
presence: tested 46, could not test 11
absence: tested 18, could not test 39
mismatches: 0
```

Presence is that a marked device answers on a port of its entry in every configuration with it. Absence is that those ports stop answering without it. An entry goes untested where its device is never absent, where the port answers whatever the setting says, or where no configuration of the sweep installs its ports. The script names each such exception with its reason.

A measurement proves that a device answers, never that it is the one the entry names: for the unmarked entries, and for a wrong device that answers like the right one, the reading is the only check.
