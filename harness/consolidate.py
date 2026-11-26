"""consolidate.py: copy the lanes' dictionaries into their trees and merge the tables.

Lanes under lanes/<lane>/pkg mirror their tree: knowledge_rows/ (with chips/ and cpus/
where the tree has them) and knowledge_index/. A dictionary copied over one the tree
already has is reported, never silently replaced; callees and document tables are merged
by union, and a key with two different values stops the run.
"""
import json
import os
import shutil
import sys

import kb_paths

STATE = str(kb_paths.STATE)
TREES = {prefix: str(root) for prefix, (root, _) in kb_paths.TREES_BY_PREFIX.items()}
conflicts = []


def tree_of(lane):
    for prefix, tree in TREES.items():
        if lane.startswith(prefix + "-"):
            return tree
    raise SystemExit(f"no tree for lane {lane}")


def merge(path, key, base):
    """Union a table of decisions or documents into base[key]; a differing value is a conflict."""
    if not os.path.isfile(path):
        return
    new = json.load(open(path))
    have = base.setdefault(key, {})
    for name, value in (new.get(key) or {}).items():
        if name in have and have[name] != value:
            conflicts.append((path, name, have[name], value))
            continue
        have.setdefault(name, value)


def main():
    moved = replaced = 0
    # An argument (dx-, core-, mame-) integrates only those lanes: another tree's lanes may be
    # behind that tree's corrections, and copying all of them would undo them.
    prefix = sys.argv[1] if len(sys.argv) > 1 else ""
    for lane in sorted(os.listdir(f"{STATE}/lanes")):
        if prefix and not lane.startswith(prefix):
            continue
        pkg = f"{STATE}/lanes/{lane}/pkg"
        if not os.path.isdir(pkg):
            continue
        tree = tree_of(lane)
        for root, _, files in os.walk(f"{pkg}/knowledge_rows"):
            rel = os.path.relpath(root, f"{pkg}/knowledge_rows")
            dst = os.path.join(tree, "knowledge_rows", rel)
            os.makedirs(dst, exist_ok=True)
            for f in files:
                if f == "callees.json" or not f.endswith(".json"):
                    continue
                src, out = os.path.join(root, f), os.path.join(dst, f)
                if os.path.isfile(out):
                    replaced += 1
                    print(f"REPLACES {out}")
                shutil.copyfile(src, out)
                moved += 1
        # the callee table beside the dictionaries (chips/ and cpus/ keep their own file)
        for rel in ("", "chips", "cpus"):
            src = os.path.join(f"{pkg}/knowledge_rows", rel, "callees.json")
            if not os.path.isfile(src):
                continue
            dst = os.path.join(tree, "knowledge_rows", rel, "callees.json")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            current = json.load(open(dst)) if os.path.isfile(dst) else {"format": "scry-knowledge-callees/1", "callees": {}}
            merge(src, "callees", current)
            json.dump(current, open(dst, "w"), indent=1, sort_keys=False)
        # the document table
        src = f"{pkg}/knowledge_index/datasheets.json"
        if os.path.isfile(src):
            dst = os.path.join(tree, "knowledge_index", "datasheets.json")
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            current = json.load(open(dst)) if os.path.isfile(dst) else {"format": "scry-knowledge-datasheets/1", "datasheets": {}}
            key = "datasheets" if "datasheets" in current else "documents"
            merge(src, key, current)
            json.dump(current, open(dst, "w"), indent=1)
    print(f"copied {moved} dictionaries, {replaced} over an existing one")
    if conflicts:
        print(f"CONFLICTS {len(conflicts)}")
        for path, name, old, new in conflicts:
            print(f"  {os.path.basename(path)} {name}: {old!r} vs {new!r}")
        return 1
    return 0


sys.exit(main())
