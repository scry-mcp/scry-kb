"""inventory.py: write INVENTORY.md from the three knowledge trees and manifest.tsv.

The three trees are read through kb_paths (KB_TREES); each tree's dictionaries are grouped
into the subsystem that owns them, and every document in manifest.tsv is listed under the
tree whose datasheets index holds it, with the dictionaries that quote it. Without --write
the file is compared with what would be written and the run fails when they differ.
"""
import argparse
import csv
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import kb_paths

REPO = Path(__file__).resolve().parent.parent
MANIFEST = REPO / "manifest.tsv"
INVENTORY = REPO / "INVENTORY.md"

#: The subsystem each dictionary belongs to, in the order the tree is read.
SUBSYSTEMS = {
    "dx": [
        ("Video: the VGA and its chips", [
            "int10", "vgfx", "vseq", "vattr", "vcrtc", "vdac", "vmisc", "vother",
            "vga_ati", "vga_paradise", "vga_s3", "vga_tseng", "vga_xga", "tandy-palette",
        ]),
        ("Sound", [
            "cms", "disney", "gus", "imfc", "innova", "mpu401", "mpu401-commands", "pas",
            "ps1_sound", "sblaster", "sblaster-commands", "speaker", "tandy", "wss",
        ]),
        ("Storage", ["fdc", "ide", "int13"]),
        ("Buses and board devices", ["pci_bus", "kbc8042", "lpt", "gameport", "irqs",
                                     "vectors", "ports"]),
        ("DOS and BIOS services", [
            "bda", "memory", "dos-errors", "int15", "int16", "int1a", "int21", "int2f",
            "int31", "int33", "int67", "xms", "keys",
        ]),
    ],
    "mame": [
        ("Sound", [
            "aica", "ay8910", "ay8910-device", "c140", "c219", "c352", "c6280", "es5505",
            "es5506", "k007232", "k054539", "msm5205", "msm5205-device", "nes_apu",
            "okim6295", "okim6295-commands", "okim6295-device", "pokey", "qsound", "rf5c68",
            "scsp", "upd7759", "upd7759-commands", "upd7759-device", "x1010-device",
            "x1010-registers", "ym2151", "ym2203", "ym2608", "ym2610", "ym2612", "ym3526",
            "ym3526-device", "ymf278b", "ymopm-device", "ymopn-device",
        ]),
        ("Video and display", [
            "ppu2c0x", "sega315_5124", "sega315_5124-device", "sega315_5124-regs",
            "sega315_5313", "sega315_5313-commands", "sega315_5313-device",
            "sega315_5313-regs", "tms9928a", "v9938", "hd44780",
        ]),
        ("Controllers and peripherals", [
            "6821pia-device", "6850acia-device", "acia6850", "i8251", "i8251-commands",
            "i8251-device", "i8255", "i8255-commands", "i8255-device", "mc68681",
            "mc68681-commands", "mc68681-device", "pia6821", "z80scc", "z80scc-commands",
            "z80scc-device", "z80scc-ports", "z80sio", "z80sio-commands", "z80sio-device",
            "z80sio-ports", "upd1990a", "upd1990a-commands", "upd1990a-device",
        ]),
        ("CPUs", ["m68000-vectors", "m6809-vectors", "v30-vectors"]),
    ],
    "core": [
        ("Sound chips", ["saa1099", "saa1099-device", "sn76496", "sn76496-device",
                         "ym3812", "ymf262", "ymopl-device"]),
        ("DMA and interrupt controllers", ["am9517a", "am9517a-device", "pic8259",
                                           "pic8259-commands", "pic8259-device"]),
        ("Timers", ["pit8253", "pit8253-device"]),
        ("Serial ports", ["ins8250", "ins8250-device"]),
        ("Real-time clock", ["mc146818", "mc146818-device"]),
        ("Video controller", ["mc6845", "mc6845-device"]),
        ("CPUs", ["z80-vectors"]),
    ],
}

#: What each tree serves, as the name a reader meets first.
MACHINES = {
    "dx": "DOSBox-X, the DOS PC and its boards",
    "mame": "MAME, the arcade and console machines",
    "core": "scry-core, the chips both servers share",
}

TREE_ROOTS = {prefix: root for prefix, (root, _) in kb_paths.TREES_BY_PREFIX.items()}

#: The order the trees are told in: DOSBox-X, MAME, then the shared core.
ORDER = ["dx", "mame", "core"]


def read_dictionaries(tree, root):
    """Return {name: (path, document)} for one tree's dictionaries."""
    rows = root / "knowledge_rows"
    if not rows.is_dir():
        raise SystemExit(f"INVALID: no knowledge_rows under {root}")
    found = {}
    for path in sorted(rows.rglob("*.json")):
        if path.name == "callees.json":
            continue
        found[path.stem] = path
    return found


def counts(path):
    doc = json.loads(path.read_text())
    entries = doc.get("entries", [])
    return len(entries), sum(len(e.get("rows", [])) for e in entries)


def document_refs(path):
    """Every `datasheet:<name>` ref a dictionary's entries carry."""
    doc = json.loads(path.read_text())
    refs = set()

    def walk(node):
        if isinstance(node, dict):
            ref = node.get("ref")
            if isinstance(ref, str) and ref.startswith("datasheet:"):
                refs.add(ref.split(":", 1)[1])
            for value in node.values():
                walk(value)
        elif isinstance(node, list):
            for value in node:
                walk(value)

    walk(doc.get("entries", []))
    return refs


def documents_by_tree():
    """The manifest's documents, each under the tree whose datasheets index holds it."""
    index = {}
    for tree, root in TREE_ROOTS.items():
        path = root / "knowledge_index" / "datasheets.json"
        if not path.is_file():
            raise SystemExit(f"INVALID: no datasheets index under {root}")
        for name in json.loads(path.read_text()).get("datasheets", {}):
            index[name] = tree
    groups = {tree: [] for tree in TREE_ROOTS}
    with MANIFEST.open(newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            name = row["document"]
            tree = index.get(name)
            if tree is None:
                raise SystemExit(f"INVALID: manifest document not in any datasheets index: {name}")
            groups[tree].append(row)
    return groups


def render():
    trees = {}
    for tree, root in TREE_ROOTS.items():
        trees[tree] = read_dictionaries(tree, root)

    groups = documents_by_tree()

    fed = {}
    for tree, paths in trees.items():
        for name, path in paths.items():
            for document in document_refs(path):
                fed.setdefault(document, []).append(f"{name}")

    lines = []
    add = lines.append
    add("# Inventory")
    add("")
    add("What this repository holds, written from the three knowledge trees and `manifest.tsv`.")
    add("Regenerate it with `python3 harness/inventory.py --write`; a run without `--write`")
    add("fails when the file and the trees disagree.")
    add("")

    add("## Summary")
    add("")
    add("| tree | dictionaries | entries | rows | documents |")
    add("|---|---|---|---|---|")
    total = [0, 0, 0, 0]
    for tree in ORDER:
        dicts = trees[tree]
        entries = rows = 0
        for path in dicts.values():
            e, r = counts(path)
            entries += e
            rows += r
        docs = len(groups[tree])
        add(f"| {MACHINES[tree]} | {len(dicts)} | {entries} | {rows} | {docs} |")
        total[0] += len(dicts)
        total[1] += entries
        total[2] += rows
        total[3] += docs
    add(f"| **total** | **{total[0]}** | **{total[1]}** | **{total[2]}** | **{total[3]}** |")
    add("")

    for tree in ORDER:
        dicts = trees[tree]
        add(f"## {MACHINES[tree]}")
        add("")
        assigned = set()
        for title, names in SUBSYSTEMS[tree]:
            present = [name for name in names if name in dicts]
            if not present:
                continue
            assigned.update(present)
            entries = rows = 0
            body = []
            for name in present:
                e, r = counts(dicts[name])
                entries += e
                rows += r
                body.append(f"| `{name}` | {e} | {r} |")
            add(f"### {title}")
            add("")
            add(f"{len(present)} dictionaries, {entries} entries, {rows} rows.")
            add("")
            add("| dictionary | entries | rows |")
            add("|---|---|---|")
            lines.extend(body)
            add("")
        leftover = sorted(set(dicts) - assigned)
        if leftover:
            add("### Other")
            add("")
            add("| dictionary | entries | rows |")
            add("|---|---|---|")
            for name in leftover:
                e, r = counts(dicts[name])
                add(f"| `{name}` | {e} | {r} |")
            add("")

    add("## Documents")
    add("")
    add("Each capture in `documents/`, grouped by the machine it serves. The origin is the")
    add("official page it was downloaded from; the dictionaries are the ones whose rows quote it.")
    add("")
    for tree in ORDER:
        docs = sorted(groups[tree], key=lambda row: row["document"])
        add(f"### {MACHINES[tree]} ({len(docs)} documents)")
        add("")
        add("| document | origin | dictionaries |")
        add("|---|---|---|")
        for row in docs:
            name = row["document"]
            feeds = sorted(fed.get(name, []))
            cell = ", ".join(f"`{f}`" for f in feeds) if feeds else "none"
            add(f"| `{name}` | {row['url']} | {cell} |")
        add("")

    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--write", action="store_true", help="write INVENTORY.md")
    args = parser.parse_args()

    text = render()
    name = INVENTORY.relative_to(REPO)
    if args.write:
        INVENTORY.write_text(text)
        print(f"wrote {name}")
        return 0
    if not INVENTORY.is_file():
        print(f"{name} is missing: regenerate it with python3 harness/inventory.py --write")
        return 1
    if INVENTORY.read_text() != text:
        print(f"{name} is out of date: regenerate it with python3 harness/inventory.py --write")
        return 1
    print(f"{name} is up to date")
    return 0


if __name__ == "__main__":
    sys.exit(main())
