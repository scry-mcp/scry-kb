"""sync_lanes.py: copy each tree's integrated dictionaries and callee table into its lanes' pkg.

Every key a lane holds is already in the tree, so the copy loses no lane-only entry; it brings
the lanes' closures and callee decisions to the settled base."""
import glob
import os
import shutil

import kb_paths

STATE = str(kb_paths.STATE)
TREES = {prefix: str(root) for prefix, (root, _) in kb_paths.TREES_BY_PREFIX.items()}

copied = 0
for lane in sorted(os.listdir(f"{STATE}/lanes")):
    tree = TREES.get(lane.split("-")[0])
    if tree is None:
        continue
    for pkg_file in glob.glob(f"{STATE}/lanes/{lane}/pkg/knowledge_rows/**/*.json", recursive=True):
        rel = os.path.relpath(pkg_file, f"{STATE}/lanes/{lane}/pkg/knowledge_rows")
        src = os.path.join(tree, "knowledge_rows", rel)
        if os.path.isfile(src):
            shutil.copyfile(src, pkg_file)
            copied += 1
    for rel in ("", "chips", "cpus"):
        pkg = os.path.join(f"{STATE}/lanes/{lane}/pkg/knowledge_rows", rel, "callees.json")
        src = os.path.join(tree, "knowledge_rows", rel, "callees.json")
        if os.path.isfile(src) and os.path.isfile(pkg):
            shutil.copyfile(src, pkg)
print(f"copied {copied} dictionaries")
