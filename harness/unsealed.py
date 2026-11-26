"""unsealed.py: list every entry whose official part has no seal, with the slice that wrote it.

Run from the core tree with UV_NO_SYNC=1. Writes unsealed-<tree>.tsv into KB_STATE only."""
import csv
import os
from pathlib import Path

import kb_paths
from scry_core.knowledge import rows, sealed

STATE = str(kb_paths.STATE)
TREES = {name: str(root) for name, (root, _) in kb_paths.TREES_BY_PREFIX.items()}


def writers(tree):
    """(dictionary stem, key) -> the slice that wrote it, and stem -> the lane that holds it."""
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


for tree, path in TREES.items():
    root = Path(path)
    lock = sealed.read_lock(root / "knowledge_index" / "rows-lock.json")
    by, lane_of = writers(tree)
    with open(f"{STATE}/unsealed-{tree}.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["dictionary", "entry", "writer"])
        for path_json in sorted((root / "knowledge_rows").rglob("*.json")):
            if path_json.name == "callees.json":
                continue
            d, _ = rows.read(path_json)
            for e in d.entries:
                if lock.standing(d, e).startswith(sealed.UNSEALED):
                    writer = by.get((path_json.stem, e.key),
                                    f"lane {lane_of.get(path_json.stem, 'unknown')} writer")
                    w.writerow([str(path_json), e.id, writer])
    print(tree, "list written")
