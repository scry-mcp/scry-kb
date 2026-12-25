# Which ports each DOSBox-X setting installs

A sweep of 2026-12-25 over every port a served `port` entry covers, so that a port entry's device can be checked against what DOSBox-X really installs.

The run used DOSBox-X 2026.12.01, headless, driven through the DOSBox-X MCP server. `harness/port_devices.py` asked the debugger's `PORTINFO` about 897 ports, plus the control port 0x5000.

A port answers when any of the six accesses `PORTINFO` reports reaches a device. [`sweep.tsv`](sweep.tsv) has one line per port: the configurations where it answers at the first prompt, and those where the DOS prompt changes it.

## Configurations

`all` turns every optional device on, on `machine=svga_s3`. Each other configuration changes `all` as the table says; `default`, `tandy` and `tandy-no-tandysound` start from an empty conf.

| configuration | setting | `EMU MACHINE` |
|---|---|---|
| `default` | empty conf | `VGA S3 Trio` |
| `all` | `sbtype=sb16`, `oplmode=auto`, `gus=true`, `mpu401=intelligent`, `joysticktype=2axis`, `serial2=dummy`, `parallel1=printer`, IDE primary and secondary and FDC on, `tandy=on` | `VGA S3 Trio` |
| `no-sblaster` | `sbtype=none` | `VGA S3 Trio` |
| `no-adlib` | `oplmode=none` | `VGA S3 Trio` |
| `no-sblaster-opl3` | `sbtype=none`, `oplmode=opl3` | `VGA S3 Trio` |
| `sb1` | `sbtype=sb1` | `VGA S3 Trio` |
| `opl2` | `oplmode=opl2` | `VGA S3 Trio` |
| `no-gus` | `gus=false` | `VGA S3 Trio` |
| `no-mpu401` | `mpu401=none` | `VGA S3 Trio` |
| `no-gameport` | `joysticktype=none` | `VGA S3 Trio` |
| `no-serial` | `serial2` to `serial9` disabled | `VGA S3 Trio` |
| `no-parallel` | `parallel1=disabled` | `VGA S3 Trio` |
| `no-ide` | IDE primary and secondary off | `VGA S3 Trio` |
| `no-fdc` | FDC off | `VGA S3 Trio` |
| `no-disk` | IDE and FDC off | `VGA S3 Trio` |
| `no-tandysound` | `tandy=off` | `VGA S3 Trio` |
| `none` | every `no-` setting above, `oplmode=none` | `VGA S3 Trio` |
| `tandy` | `machine=tandy` | `Tandy` |
| `tandy-all` | `all` with `machine=tandy` | `Tandy` |
| `tandy-no-tandysound` | `machine=tandy`, `tandy=off` | `Tandy` |

## What the two controls show

- 0x022C answers with a Sound Blaster (`default`, `all`) and not with `sbtype=none` (`no-sblaster`, `none`).
- 0x5000, a port no entry covers, answers in no configuration.

## At the first prompt and at the DOS prompt

Every optional device's handlers are there at the first prompt: each configuration's differences are already visible. The set of answering ports still grows once the guest has booted, the same way in every configuration of a machine.

| machine | ports that answer only at the DOS prompt |
|---|---|
| `svga_s3` | 0x28, 0x29, 0x2A, 0x20B, 0x279, 0x3D4, 0x3D5, 0x3DA |
| `tandy` | 0x28, 0x29, 0x2A, 0x20B, 0x279 |

No port stops answering.

## One signature port per device

A signature port answers in every configuration with the device present, and in none with it absent. All hold for the default base addresses only.

| device | signature | answers for | why none, or what to know |
|---|---|---|---|
| `motherboard` | 0x0021 | every configuration | never absent |
| `video` | none | | VGA and Tandy share no video port at the first prompt; never absent |
| `sblaster` | 0x022C | 0x226, 0x227, 0x22A to 0x22F | |
| `adlib` | 0x038A | 0x228, 0x229, 0x38A, 0x38B | 0x388 and 0x389 answer in every configuration |
| `gus` | 0x0240 | 0x240 to 0x24F, 0x340 to 0x34F | `gus=true` installs nothing on `machine=tandy` |
| `mpu401` | 0x0330 | 0x330, 0x331 | |
| `gameport` | none | | 0x201 answers in every configuration, `joysticktype=none` included |
| `serial` | none | 0x2F8 to 0x2FF tell COM2 alone | the server puts its input line on COM1, so 0x3F8 always answers |
| `parallel` | 0x0378 | 0x378 to 0x37A | |
| `disk` | 0x03F7 | 0x3F7 | answers with IDE or FDC; 0x1F0 tells IDE alone and 0x3F2 FDC alone |
| `tandysound` | 0x00C1 | 0xC1, 0xC5, 0xC7 | on `svga_s3` it needs `tandy=on` |

AdLib is absent with `oplmode=none`, and also with `oplmode=auto` and `sbtype=none`. DOSBox-X still installs a handler on 0x388 and 0x389 then, which forwards to the GUS (`src/hardware/sblaster.cpp`, `case OPL_none`).

`JOYSTICK` installs 0x201 whatever `joysticktype` says (`src/hardware/joystick.cpp`).

## What a port entry's check has to allow for

- `default` has no GUS, no FDC and no Tandy sound.
- With Tandy sound on (`tandy=on` on `svga_s3`, or `machine=tandy`), 0x88 to 0x8F, 0xC2 and the even ports 0xC8 to 0xDE stop answering.
- 0x3D4, 0x3D5 and 0x3DA answer on `svga_s3` only at the DOS prompt.

## Running it again

```sh
python3 harness/port_devices.py --out sweep.tsv --raw sweep.json
```

`DOSBOX_X_BINARY` names the DOSBox-X; `--server` names the MCP server command.
