"""carry.py <lane>: entries a finished slice left unwritten go to the head of the lane's next
slice (or a new last one). A ranged entry holding a key, or the covering entry a merged.tsv
names, leaves the key written."""
import csv
import os
import sys

import kb_paths
import kb_resolve

STATE = str(kb_paths.STATE)
lane = sys.argv[1]


def merged(sd):
    """(dictionary, listed key) -> the key of the entry that covers it."""
    out = {}
    path = f"{sd}/merged.tsv"
    if os.path.isfile(path):
        for row in csv.reader(open(path), delimiter="\t"):
            if len(row) >= 3 and row and not row[0].lstrip().startswith("#"):
                out[(row[0], row[1])] = row[2]
    return out


rows = [r for r in csv.reader(open(f"{STATE}/slices.tsv"), delimiter="\t")]
mine = [r for r in rows if r[0] == lane]
for i, r in enumerate(mine):
    sd = f"{STATE}/lanes/{lane}/{r[1]}"
    if not os.path.exists(f"{sd}/DONE") or os.path.exists(f"{sd}/CARRIED"): continue
    cover = merged(sd)
    lines = open(f"{sd}/entries.tsv").read().splitlines()
    left = []
    for line in lines:
        stem, eid, key = line.split("\t")[:3]
        if kb_resolve.written(stem, key, r[6], merged_key=cover.get((stem, key))):
            continue
        left.append(line)
    open(f"{sd}/CARRIED", "w").write(f"{len(left)}\n")
    if not left: continue
    if len(left) == len(lines):
        # nothing of the slice was written (a document that needs OCR, a blocker): the lane stops
        # and is not carried: its entries wait in the slice's own list for a rerun
        open(f"{STATE}/lanes/{lane}/PARKED", "a").write(f"{r[1]} wrote none of its {len(left)} entries\n")
        print(r[1], "wrote nothing: parked, not carried"); continue
    if i + 1 < len(mine):
        nsd = f"{STATE}/lanes/{lane}/{mine[i + 1][1]}"; old = open(f"{nsd}/entries.tsv").read()
        open(f"{nsd}/entries.tsv", "w").write("\n".join(left) + "\n" + old)
        nxt = mine[i + 1]
    else:
        sid = f"{lane}-{len(mine) + 1:02d}"; nsd = f"{STATE}/lanes/{lane}/{sid}"; os.makedirs(nsd, exist_ok=True)
        open(f"{nsd}/entries.tsv", "w").write("\n".join(left) + "\n")
        nxt = [lane, sid, r[2], "", "0", r[5], r[6]]; rows.append(nxt); mine.append(nxt)
    stems = [s for s in nxt[3].split(",") if s]
    for line in left:
        if line.split("\t")[0] not in stems: stems.append(line.split("\t")[0])
    nxt[3] = ",".join(stems)
    print(r[1], "carried", len(left), "to", nxt[1])
with open(f"{STATE}/slices.tsv", "w") as f:
    for r in rows: f.write("\t".join(r) + "\n")
