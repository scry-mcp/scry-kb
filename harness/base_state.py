"""base_state.py: load each tree's rows base and count what it serves, holds back and has unsealed.

Run from the core tree with UV_NO_SYNC=1 (the tool is there). Read-only."""
from pathlib import Path

import kb_paths
from scry_core.knowledge import base, sealed

TREES = {name: str(root) for name, (root, _) in kb_paths.TREES_BY_PREFIX.items()}

for name, path in TREES.items():
    root = Path(path)
    lock = sealed.read_lock(root / "knowledge_index" / "rows-lock.json")
    b = base.Base.load(root, lock=lock)
    served = held = unsealed = 0
    held_ids = []
    from scry_core.knowledge import rows
    for f in sorted((root / "knowledge_rows").rglob("*.json")):
        if f.name == "callees.json":
            continue
        d, faults = rows.read(f)
        for e in d.entries:
            standing = lock.standing(d, e)
            if standing == sealed.SERVED:
                served += 1
            elif standing.startswith(sealed.UNSEALED):
                unsealed += 1
                held_ids.append((f.stem, e.id, standing))
            else:
                held += 1
                held_ids.append((f.stem, e.id, standing))
    print(f"{name}: dictionaries {len(b.dictionaries)}, entries {served + held + unsealed}, "
          f"served {served}, changed since sealed {held}, unsealed {unsealed}, "
          f"load faults {len(b.load_faults)}")
    for row in held_ids[:10]:
        print("   held:", *row)
