"""reader_list.py <slice dir> <dictionary folder>: write reader-entries.tsv, the ids the reader
reads. For every listed key it resolves the entries that cover it (exact, ranged, or the merged
covering entry) and names them as `rows review` names them: `scope:kind:key[:access]`. A key
nothing covers is not put in the list, and a listed merged key never appears under its own
pre-merge id."""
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
seen, lines = set(), []
for line in open(os.path.join(sd, "entries.tsv")):
    parts = line.rstrip("\n").split("\t")
    if len(parts) < 3:
        continue
    stem, key = parts[0], parts[2]
    target = cover.get((stem, key), key)
    for eid in kb_resolve.covering(stem, target, folder) or []:
        if (stem, eid) in seen:
            continue
        seen.add((stem, eid))
        lines.append(f"{stem}\t{eid}")
with open(os.path.join(sd, "reader-entries.tsv"), "w") as out:
    out.write("\n".join(lines) + "\n")
