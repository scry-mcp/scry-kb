"""seal.py: seal every entry the lanes wrote, part by part, naming the slice that wrote it
and the reader that judged it. An entry is sealed once for the official part and once per
emulator its dictionary declares, which is what the base serves on.

A listed key is sealed through every entry that covers it: its exact entries (a register's
read and its write), the ranged entry that holds it, or the covering entry its merged.tsv
names."""
import csv
import os
import subprocess
import sys

import kb_paths
import kb_resolve

STATE = str(kb_paths.STATE)
TOOL = str(kb_paths.CORE_TREE)
TREES = {prefix: (str(root), parts)
         for prefix, (root, parts) in kb_paths.TREES_BY_PREFIX.items()}
SOURCES = ["--mame", str(kb_paths.MAME_SRC), "--dosbox", str(kb_paths.DOSBOX_SRC),
           "--rbil", str(kb_paths.RBIL_SRC), "--datasheets", str(kb_paths.DOCUMENTS)]


def tree_of(lane):
    for prefix, (tree, parts) in TREES.items():
        if lane.startswith(prefix + "-"):
            return tree, parts
    raise SystemExit(f"no tree for {lane}")


def merged(path):
    """(dictionary, listed key) -> the key of the entry that covers it."""
    out = {}
    if os.path.isfile(path):
        for row in csv.reader(open(path), delimiter="\t"):
            if len(row) >= 3 and row and not row[0].lstrip().startswith("#"):
                out[(row[0], row[1])] = row[2]
    return out


def main(dry):
    # (tree, stem) -> [(slice, listed key, covering key or None, parts)]
    listed = {}
    # An argument (dx-, core-, mame-) seals only those lanes; another tree's entries are sealed
    # against its own tree and a reseal here would be refused or overwrite a later judgement.
    prefix = next((a for a in sys.argv[1:] if not a.startswith("--")), "")
    for lane in sorted(os.listdir(f"{STATE}/lanes")):
        if prefix and not lane.startswith(prefix):
            continue
        for ts in sorted(os.listdir(f"{STATE}/lanes/{lane}")):
            sd = f"{STATE}/lanes/{lane}/{ts}"
            path = f"{sd}/entries.tsv"
            if not os.path.isfile(path):
                continue
            if not os.path.exists(f"{sd}/DONE"):
                continue
            tree, parts = tree_of(lane)
            cover = merged(f"{sd}/merged.tsv")
            for line in open(path).read().splitlines():
                stem, eid, key = line.split("\t")[:3]
                listed.setdefault((tree, stem), []).append(
                    (ts, key, cover.get((stem, key)), parts))
    made = 0
    for (tree, stem), rows in sorted(listed.items()):
        folder = os.path.join(tree, "knowledge_rows")
        path = kb_resolve.find(stem, folder)
        if path is None:
            print(f"skip {tree} {stem}: no dictionary")
            continue
        lock = os.path.join(tree, "knowledge_index", "rows-lock.json")
        groups = {}
        for ts, key, covering, parts in rows:
            ids = kb_resolve.covering(stem, covering if covering is not None else key, folder)
            if not ids:
                continue
            # Every part the tree declares, not only those with a row: a writer may close the
            # emulator's code with `agrees` closures and no note, and the part still needs its seal.
            for part in sorted(parts):
                groups.setdefault((ts, part), []).extend(ids)
        for (ts, part), ids in sorted(groups.items()):
            argv = ["uv", "run", "python", "-m", "scry_core.knowledge.rows", *SOURCES,
                    "seal", path, *sorted(set(ids)), "--lock", lock, "--part", part,
                    "--by", f"slice {ts} reader", "--writer", f"slice {ts} writer"]
            if dry:
                print(os.path.basename(path), ts, part, len(set(ids)), *sorted(set(ids)))
                continue
            got = subprocess.run(argv, cwd=TOOL, capture_output=True, text=True,
                                 env={**os.environ, "UV_NO_SYNC": "1"})
            if got.returncode != 0:
                last = (got.stderr or got.stdout).strip().splitlines()[-1:]
                print(f"REFUSED {os.path.basename(path)} {ts} {part} {len(set(ids))}: {last}")
            else:
                made += len(set(ids))
    print(f"sealed {made} parts")


main("--dry" in sys.argv)
