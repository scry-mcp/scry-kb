"""unsealed_parts.py <tree>: list each entry part that has no seal or whose seal changed.

Writes unsealed-parts-<tree>.tsv into KB_STATE (dictionary, entry, part, writer). Read-only."""
import csv
import os
import sys
from pathlib import Path

import kb_paths
from scry_core.knowledge import rows, sealed

STATE = str(kb_paths.STATE)
TREES = {name: Path(root) for name, (root, _) in kb_paths.TREES_BY_PREFIX.items()}


def writers(tree):
    out, lane_of = {}, {}
    for lane in sorted(os.listdir(f"{STATE}/lanes")):
        if not lane.startswith(tree + "-"):
            continue
        for lane_file in Path(f"{STATE}/lanes/{lane}/pkg/knowledge_rows").rglob("*.json"):
            if lane_file.name != "callees.json":
                lane_of.setdefault(lane_file.stem, lane)
        for sid in sorted(os.listdir(f"{STATE}/lanes/{lane}")):
            path = f"{STATE}/lanes/{lane}/{sid}/entries.tsv"
            if not os.path.isfile(path):
                continue
            for line in open(path).read().splitlines():
                parts = line.split("\t")
                if len(parts) >= 3:
                    out.setdefault((parts[0], parts[2]), f"slice {sid} writer")
    return out, lane_of


tree = sys.argv[1]
root = TREES[tree]
lock = sealed.read_lock(root / "knowledge_index" / "rows-lock.json")
by, lane_of = writers(tree)
with open(f"{STATE}/unsealed-parts-{tree}.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["dictionary", "entry", "part", "writer"])
    for path in sorted((root / "knowledge_rows").rglob("*.json")):
        if path.name == "callees.json":
            continue
        d, _ = rows.read(path)
        for e in d.entries:
            held = lock.sealed.get(e.id, {})
            for part in sealed.parts(d):
                got = held.get(part)
                if got is None or got.seal != sealed.seal_of(d, e, part):
                    writer = by.get((path.stem, e.key),
                                    f"lane {lane_of.get(path.stem, 'unknown')} writer")
                    w.writerow([str(path), e.id, part, writer])
print(tree, "list written")
