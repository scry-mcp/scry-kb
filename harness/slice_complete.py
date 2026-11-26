"""slice_complete.py <slice dir> <dictionary folder>: exit 1 when a key of the slice's
entries.tsv is not in its dictionary. A ranged entry holding the key counts, a key the slice's
merged.tsv covers counts when its covering entry exists, so a slice that wrote nothing is
never marked done."""
import csv
import os
import sys

import kb_resolve

sd, folder = sys.argv[1], sys.argv[2]


def merged(path):
    """(dictionary, listed key) -> the key of the entry that covers it."""
    out = {}
    if os.path.isfile(path):
        for row in csv.reader(open(path), delimiter="\t"):
            if len(row) >= 3 and row and not row[0].lstrip().startswith("#"):
                out[(row[0], row[1])] = row[2]
    return out


cover = merged(os.path.join(sd, "merged.tsv"))
seen, missing = set(), []
for line in open(os.path.join(sd, "entries.tsv")):
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 3:
        continue
    pair = (parts[0], parts[2])
    if pair in seen:
        continue
    seen.add(pair)
    if not kb_resolve.written(pair[0], pair[1], folder, merged_key=cover.get(pair)):
        missing.append(pair)
if missing:
    print(f"missing {len(missing)} entries: " + ", ".join(f"{s} {k}" for s, k in missing[:8]))
    sys.exit(1)
print("all entries written")
