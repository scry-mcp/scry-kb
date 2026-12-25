#!/usr/bin/env python3
"""port_marks.py: each `port` entry's `device` against what `port_devices.py` measured.

A marked entry is judged twice. Presence: in every configuration with its device installed, at
least one of its ports answers. Absence: a port that answers with the device stops answering
without it. `--marks` holds one `<id> | <device or none> | <file:lines or ->` line per entry: each
citation has to exist under `--source`, and the device has to be the one the rows carry. The
measurement proves that a device answers, never that it is the one the entry names.

Exit: 0 no mismatch; 1 mismatches; 3 INVALID (an input not read, or no marked entry examined).
"""
import argparse
import csv
import json
import re
import sys
from pathlib import Path

sys.path[:0] = [str(Path(__file__).resolve().parent)]
import kb_paths  # noqa: E402

CITATION = re.compile(r"([\w./-]+):(\d+)(?:-(\d+))?")


def ports(*spans):
    return frozenset(p for lo, hi in spans for p in range(lo, hi + 1))


def names(text):
    return frozenset(text.split())


SVGA = names("default all no-sblaster no-adlib no-sblaster-opl3 sb1 opl2 no-gus no-mpu401 "
             "no-gameport no-serial no-parallel no-ide no-fdc no-disk no-tandysound none")
TANDY = names("tandy tandy-all tandy-no-tandysound")
EVERY = SVGA | TANDY

#: Per device: the configurations without it, and those with only a part of it, judged by neither
#: half. The system board and the display are never absent.
ABSENT = {
    "motherboard": names(""),
    "video": names(""),
    "sblaster": names("no-sblaster no-sblaster-opl3 none"),
    # `oplmode=auto` follows the Sound Blaster, so `sbtype=none` removes AdLib too.
    "adlib": names("no-sblaster no-adlib none"),
    # Off by default, and `gus=true` installs nothing on `machine=tandy`.
    "gus": names("default no-gus none") | TANDY,
    "mpu401": names("no-mpu401 none"),
    "gameport": names(""),
    "serial": names("no-serial none"),
    "parallel": names("no-parallel none"),
    "disk": names("no-disk none"),
    "tandysound": names("default no-tandysound none tandy-no-tandysound"),
}
#: The FDC is off by default, so these hold the IDE or the FDC alone.
PARTIAL = {"disk": names("default tandy tandy-no-tandysound no-ide no-fdc")}

#: Ports that answer whatever their device's setting says, so their absence shows nothing.
ALWAYS = {
    # DOSBox-X installs the game port whatever `joysticktype` says.
    "gameport": ports((0x200, 0x20F)),
    # The server puts its input line on COM1.
    "serial": ports((0x3F8, 0x3FF)),
}
#: Ports of a device that no configuration of the sweep installs it on.
NEVER_CONFIGURED = {
    # The second floppy controller and the fourth IDE channel.
    "disk": ports((0x370, 0x377), (0x168, 0x16F)),
    # COM3 and COM4.
    "serial": ports((0x3E8, 0x3EF), (0x2E8, 0x2EF)),
    # A second and a third parallel port.
    "parallel": ports((0x278, 0x27F), (0x3BC, 0x3BF)),
    # The ATI, MDA and Hercules machines.
    "video": ports((0x1CE, 0x1CF), (0x3B0, 0x3BF)),
}
#: Ports among those that another device answers: the Plug and Play index, the secondary IDE.
ANOTHERS = ports((0x279, 0x279), (0x376, 0x377))
#: Ports the sweep installs a device on only on one machine, whatever the entry's scope.
ONLY_ON = {
    # The Tandy DAC's aliases, on a VGA machine with `tandy=on`.
    "tandysound": [(ports((0x1E0, 0x1E7)), SVGA)],
    # The CGA CRT mirrors, which the Tandy has too.
    "video": [(ports((0x3D0, 0x3D3), (0x3D6, 0x3D7)), TANDY)],
}

#: Ports another handler answers in a configuration without the device: (ports, where, why).
STAYS = {
    device: [
        (ports((0x388, 0x389)), EVERY, "without AdLib 0x388 and 0x389 forward to the GUS"),
    ]
    for device in ("adlib", "sblaster")
}
STAYS["sblaster"].append(
    (ports((0x220, 0x223), (0x228, 0x229), (0x38A, 0x38B)), names("no-sblaster-opl3"),
     "`oplmode=opl3` keeps the FM ports with no Sound Blaster"))
STAYS["tandysound"] = [
    (frozenset(range(0xC0, 0xDF, 2)), ABSENT["tandysound"],
     "the second DMA controller keeps these even ports where Tandy sound is off"),
]
#: Ports nothing answers in a configuration with the device: (ports, where, why).
SILENT = {
    "motherboard": [
        (ports((0x88, 0x8F), (0xC2, 0xC2)) | frozenset(range(0xC8, 0xDF, 2)),
         EVERY - ABSENT["tandysound"], "Tandy sound closes these DMA ports"),
    ],
    "adlib": [
        (ports((0x220, 0x223)), names("opl2"),
         "a single OPL2 installs nothing at the Sound Blaster's base"),
    ],
}


class Invalid(Exception):
    pass


def read_sweep(path):
    """{port: the configurations where it answers, at either prompt}."""
    with open(path, encoding="ascii", newline="") as handle:
        out = {}
        for row in csv.DictReader(handle, delimiter="\t"):
            found = set()
            for column in ("answers_in", "differs_at_dos_prompt_in"):
                if not row[column]:
                    raise Invalid(f"{path}: a line without its `{column}`: {row}")
                found |= set(row[column].split(",")) - {"-"}
            if found - EVERY:
                raise Invalid(f"{path}: unknown configuration {sorted(found - EVERY)}")
            out[int(row["port"], 16)] = frozenset(found)
    return out


def read_marks(path):
    out = {}
    for line in Path(path).read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        fields = [f.strip() for f in line.split("|")]
        if len(fields) != 3 or fields[0] in out:
            raise Invalid(f"{path}: not one `id | device | citation` line per entry: {line!r}")
        out[fields[0]] = (fields[1], fields[2])
    return out


def read_rows(directory):
    """{id: (scope, the ports it covers, its device or none)} of every `port` entry."""
    out = {}
    for path in sorted(Path(directory).glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("kind") != "port":
            continue
        for entry in data.get("entries", ()):
            lo, _, hi = entry["key"].partition("..")
            covered = range(int(lo, 16), int(hi or lo, 16) + 1)
            out[f"{data['scope']}:port:{entry['key']}"] = (data["scope"], covered,
                                                           entry.get("device", "none"))
    return out


def check_premise(sweep):
    for device, held in NEVER_CONFIGURED.items():
        heard = sorted(p for p in held - ANOTHERS if sweep.get(p))
        if heard:
            raise Invalid(f"0x{heard[0]:04X} is named as never configured for {device} and "
                          "answers in the sweep")


def citation_faults(cited, source):
    found = CITATION.findall(cited)
    if not found or CITATION.sub("", cited).strip(" ,;"):
        return [f"cites {cited!r}, not file:lines"]
    faults = []
    for name, first, last in found:
        path = (Path(source) / name).resolve()
        first, last = int(first), int(last or first)
        if not path.is_relative_to(Path(source).resolve()) or not path.is_file():
            faults.append(f"cites {name}, which is not in the source")
        elif not 0 < first <= last <= len(path.read_bytes().splitlines()):
            faults.append(f"cites {name}:{first}-{last}, lines the file does not have")
    return faults


def excused(table, device, held):
    """The configurations where `table` names every port of `held` for `device`."""
    return frozenset().union(*(where for named, where, _ in table.get(device, ())
                               if held <= named))


def configurations(scope, device, covered):
    """Those with the device and those without it, among those the entry's machine applies to."""
    machine = TANDY if scope == "tandy" else SVGA if device == "video" else EVERY
    for named, only in ONLY_ON.get(device, ()):
        if covered <= named:
            machine = only
    absent = ABSENT[device] & machine
    return machine - absent - PARTIAL.get(device, frozenset()), absent


def judge(scope, covered, device, sweep):
    """(presence, absence): each a list of faults, or None when the sweep cannot test it."""
    unknown = [p for p in covered if p not in sweep]
    if unknown:
        raise Invalid(f"the sweep never probed 0x{unknown[0]:04X}")
    wanted = [p for p in covered if p not in NEVER_CONFIGURED.get(device, ())]
    present, absent = configurations(scope, device, frozenset(covered))
    if not wanted:
        return None, None
    # A port nothing ever answers neither earns nor spoils an exception.
    heard = frozenset(p for p in wanted if sweep[p])
    spared = excused(SILENT, device, heard) if heard else frozenset()
    silent = [c for c in sorted(present - spared)
              if not any(c in sweep[p] for p in wanted)]
    presence = [f"no port answers with {device} in {', '.join(silent)}"] if silent else []
    tested, absence = False, []
    for port in wanted:
        if not sweep[port] & present or port in ALWAYS.get(device, ()) or not absent:
            continue
        judged = absent - excused(STAYS, device, frozenset({port}))
        if not judged:
            continue
        tested = True
        stays = sorted(sweep[port] & judged)
        if stays:
            absence.append(f"0x{port:04X} answers without {device} in {', '.join(stays)}")
    return presence, absence if tested else None


def main():
    args = argparse.ArgumentParser(description=__doc__,
                                   formatter_class=argparse.RawDescriptionHelpFormatter)
    reports = Path(__file__).resolve().parent.parent / "reports" / "port-devices"
    args.add_argument("--sweep", default=str(reports / "sweep.tsv"))
    args.add_argument("--marks", default=str(reports / "marks.tsv"))
    args.add_argument("--rows", default=str(kb_paths.DX_TREE / "src/scry_dosbox_x/knowledge_rows"),
                      help="the directory of dictionaries (default: the checkout's)")
    args.add_argument("--source", default=str(kb_paths.DOSBOX_SRC),
                      help="the DOSBox-X tree the citations are lines of")
    opts = args.parse_args()
    try:
        sweep, marks, rows = read_sweep(opts.sweep), read_marks(opts.marks), read_rows(opts.rows)
        if not Path(opts.source).is_dir():
            raise Invalid(f"{opts.source}: no source tree to check the citations against")
        check_premise(sweep)
        stray = sorted(set(marks) - set(rows))
        if stray:
            raise Invalid(f"{opts.marks} marks no entry of the rows: {stray[:5]}")
        mismatches, tested, untested, examined = [], [0, 0], [0, 0], 0
        for ident, (scope, covered, device) in rows.items():
            if ident not in marks:
                mismatches.append(f"{ident}: no line in the marks")
                continue
            marked, cited = marks[ident]
            if marked == "none" and cited != "-":
                mismatches.append(f"{ident}: cites {cited!r} for no device")
            if marked != device:
                mismatches.append(f"{ident}: the rows say {device}, the marks say {marked}")
            if device == "none":
                continue
            if device not in ABSENT:
                mismatches.append(f"{ident}: {device} is no device of the list")
                continue
            examined += 1
            mismatches += [f"{ident}: {f}" for f in citation_faults(cited, opts.source)]
            for half, faults in enumerate(judge(scope, covered, device, sweep)):
                if faults is None:
                    untested[half] += 1
                    continue
                tested[half] += 1
                mismatches += [f"{ident}: {f}" for f in faults]
        if not sum(tested):
            raise Invalid(f"no marked entry in {opts.rows} could be tested: nothing examined")
    except (Invalid, OSError, ValueError, KeyError, TypeError) as error:
        print(f"INVALID: {error}", file=sys.stderr)
        return 3
    for line in mismatches:
        print(f"MISMATCH {line}")
    print(f"port entries {len(rows)}; in the marks {len(marks)}; with a device {examined}")
    print(f"presence: tested {tested[0]}, could not test {untested[0]}")
    print(f"absence: tested {tested[1]}, could not test {untested[1]}")
    print(f"mismatches: {len(mismatches)}")
    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
