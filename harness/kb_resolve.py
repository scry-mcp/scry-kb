"""kb_resolve.py: one answer to "which entry covers this listed key", shared by
slice_complete, carry, seal and reader_list.

A listed key is covered by an entry whose key equals it, or, when the entry's key is a range
(`0x0E..0x0F`), whose range holds it. An entry is named as the rows format names it,
`scope:kind:key[:access]` (the tool's `entry_id`); the access is part of the identity, so a
register's read and write entries of the same key are two different entries.
"""
import glob
import json
import os


def _bounds(text):
    lo, hi = text.split("..", 1)
    return int(lo.split(":")[0], 0), int(hi.split(":")[0], 0)


def within(key, ranged):
    """Whether a listed key, a point or a range of its own, falls inside a ranged entry's key."""
    kp, rp = key.split("/"), ranged.split("/")
    if len(kp) != len(rp) or kp[:-1] != rp[:-1] or ".." not in rp[-1]:
        return False
    lo, hi = _bounds(rp[-1])
    if ".." in kp[-1]:
        klo, khi = _bounds(kp[-1])
        return lo <= klo and khi <= hi
    try:
        return lo <= int(kp[-1].split(":")[0], 0) <= hi
    except ValueError:
        return False


def entry_id(doc, entry):
    if doc.get("scope") is None or doc.get("kind") is None:
        raise SystemExit(f"a dictionary has no scope or kind: {entry.get('key')!r}")
    acc = entry.get("access") or ""
    return f"{doc['scope']}:{doc['kind']}:{entry['key']}" + (f":{acc}" if acc else "")


def find(stem, folder):
    """The path of the dictionary file for `stem`, the flat folder first, or None."""
    for path in [os.path.join(folder, f"{stem}.json"),
                 *sorted(glob.glob(os.path.join(folder, "**", f"{stem}.json"), recursive=True))]:
        if os.path.isfile(path):
            return path
    return None


def load(stem, folder):
    """(the dictionary document, its entries), or (None, []) when no file holds the stem."""
    path = find(stem, folder)
    if path is None:
        return None, []
    doc = json.load(open(path))
    return doc, doc.get("entries", [])


def exact_ids(stem, key, folder):
    """The ids of the entries whose key is exactly `key` (a read and a write are two)."""
    doc, entries = load(stem, folder)
    if doc is None:
        return []
    return [entry_id(doc, e) for e in entries if e.get("key") == key]


def covering(stem, key, folder):
    """The ids that cover a listed key: its exact entries, else the ranged entry that holds it.
    An empty list means the dictionary holds nothing for the key; None means no dictionary."""
    doc, entries = load(stem, folder)
    if doc is None:
        return None
    exact = [entry_id(doc, e) for e in entries if e.get("key") == key]
    if exact:
        return exact
    return [entry_id(doc, e) for e in entries
            if e.get("key") and ".." in e["key"] and within(key, e["key"])]


def written(stem, key, folder, merged_key=None):
    """Whether a listed key is written: its merged covering entry, an exact key, or a range.
    One entry may legitimately cover a key the old list named twice (a read and its readback),
    so the count of listed lines is not a requirement."""
    if merged_key is not None:
        return bool(covering(stem, merged_key, folder))
    return bool(covering(stem, key, folder))
