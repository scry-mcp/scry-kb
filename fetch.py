#!/usr/bin/env python3
"""fetch.py: check the material this repository keeps, and rebuild the MAME tree from its tarball.

The manifest holds the chain of every document the base was written from: the URL it came from,
the source document's SHA-256, the stored PDF's SHA-256 and the capture's SHA-256. Nothing is
regenerated here; the check only proves that the bytes on disk are the bytes the chain records.

  python3 fetch.py --verify            every hash in manifest.tsv and sources.tsv
  python3 fetch.py --materialise DIR   extract sources/mame0289.tar.gz into DIR/mame-mame0289
  python3 fetch.py --download DOC      download one document and compare its original hash
  python3 fetch.py --download-tarball  download the MAME release again and compare its hash

Exit 0 is a check that passed, 1 a check that found a mismatch, 3 INVALID: a manifest or a file
could not be read, or a manifest held no rows.
"""
import argparse
import csv
import hashlib
import os
import sys
import tarfile
import tempfile
import urllib.request

TARBALL = "sources/mame0289.tar.gz"
TARBALL_URL = "https://github.com/mamedev/mame/archive/refs/tags/mame0289.tar.gz"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def check_one(root, rel, want, problems):
    path = os.path.join(root, rel)
    if not os.path.isfile(path):
        problems.append((rel, "missing", want))
        return False
    got = sha256(path)
    if got != want:
        problems.append((rel, got, want))
        return False
    return True


def verify(root):
    checked = 0
    problems = []
    rows = read_tsv(os.path.join(root, "manifest.tsv"))
    if not rows:
        print("INVALID manifest.tsv holds no documents")
        return 3
    for r in rows:
        for rel, want in (("documents/" + r["source"], r["stored_sha256"]),
                          ("documents/" + r["document"], r["capture_sha256"])):
            checked += 1
            check_one(root, rel, want, problems)
    src = read_tsv(os.path.join(root, "sources.tsv"))
    if not src:
        print("INVALID sources.tsv holds no files")
        return 3
    for r in src:
        checked += 1
        check_one(root, r["path"], r["sha256"], problems)
    for rel, got, want in problems:
        print(f"MISMATCH {rel}: {got} != {want}")
    print(f"verified {checked - len(problems)} of {checked} files "
          f"({len(rows)} documents)")
    return 1 if problems else 0


def materialise(root, out):
    tarball = os.path.join(root, TARBALL)
    want = None
    for r in read_tsv(os.path.join(root, "sources.tsv")):
        if r["path"] == TARBALL:
            want = r["sha256"]
    if want is None:
        print(f"INVALID {TARBALL} is not in sources.tsv")
        return 3
    got = sha256(tarball)
    if got != want:
        print(f"MISMATCH {TARBALL}: {got} != {want}")
        return 1
    os.makedirs(out, exist_ok=True)
    with tarfile.open(tarball, "r:gz") as tf:
        tf.extractall(out, filter="data")
    print(f"extracted {TARBALL} into {out}/mame-mame0289")
    return 0


def download(url, want, problems):
    req = urllib.request.Request(url, headers={"User-Agent": "scry-kb-fetch/1"})
    with urllib.request.urlopen(req, timeout=120) as resp, tempfile.NamedTemporaryFile(delete=False) as tmp:
        h = hashlib.sha256()
        for chunk in iter(lambda: resp.read(1 << 20), b""):
            h.update(chunk)
            tmp.write(chunk)
        name = tmp.name
    got = h.hexdigest()
    os.unlink(name)
    if got != want:
        problems.append((url, got, want))
        return False
    return True


def download_tarball(root):
    want = None
    for r in read_tsv(os.path.join(root, "sources.tsv")):
        if r["path"] == TARBALL:
            want = r["sha256"]
    if want is None:
        print(f"INVALID {TARBALL} is not in sources.tsv")
        return 3
    problems = []
    if download(TARBALL_URL, want, problems):
        print(f"downloaded {TARBALL_URL}: {want}")
        return 0
    url, got, _ = problems[0]
    print(f"MISMATCH {url}: {got} != {want}")
    return 1


def download_document(root, name):
    rows = read_tsv(os.path.join(root, "manifest.tsv"))
    row = next((r for r in rows if r["document"] == name or r["source"] == name
                or r["document"].rsplit(".raw.txt", 1)[0] == name), None)
    if row is None:
        print(f"INVALID no document named {name!r} in manifest.tsv")
        return 3
    want = row["original_sha256"]
    problems = []
    for url in [row["url"], row["archive"]]:
        if not url:
            continue
        try:
            if download(url, want, problems):
                print(f"downloaded {url}: {want}")
                return 0
        except OSError as e:
            print(f"could not download {url}: {e}")
    got = problems[-1][1] if problems else "nothing fetched"
    print(f"MISMATCH {name}: {got} != {want}")
    return 1


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--root", default=os.path.dirname(os.path.abspath(__file__)))
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--verify", action="store_true")
    g.add_argument("--materialise", metavar="DIR")
    g.add_argument("--download", metavar="DOC")
    g.add_argument("--download-tarball", action="store_true")
    a = ap.parse_args(argv)
    if a.verify:
        return verify(a.root)
    if a.materialise:
        return materialise(a.root, a.materialise)
    if a.download_tarball:
        return download_tarball(a.root)
    return download_document(a.root, a.download)


if __name__ == "__main__":
    sys.exit(main())
