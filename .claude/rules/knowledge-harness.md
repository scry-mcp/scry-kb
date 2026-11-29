---
paths:
  - "harness/**"
  - "fetch.py"
  - "manifest.tsv"
  - "sources.tsv"
---

# The harness of the knowledge base

This repository holds the method that built and judged the rows base of the three SCRY servers.
This file says how to run it and where its records are.

## The knobs

The harness reads its layout from three environment variables; `harness/README.md` gives them,
what each holds and their defaults, and `harness/lib.sh` resolves them. The scripts default to
this fleet's layout, so the smoke run needs the checkouts beside this repository and the material
under the XDG state directory; a run elsewhere sets the three knobs.

## The material

`documents/` holds the captures and the PDFs, and `sources/` the MAME tarball under Git LFS.
`manifest.tsv` carries per document its URL, the original source's SHA-256, the stored file's,
the capture's and the tool that made it; `sources.tsv` covers the rest.

**A capture is never regenerated.** Every quote in the base is a digest of the capture's lines,
so a capture that changes invalidates every citation resting on it. Changing a stored PDF is a
different file, never a re-capture.

`fetch.py --verify` checks every hash in the manifest. `fetch.py --materialise` rebuilds the
extracted MAME tree that the rows tool needs; the tree is not kept, because the tarball rebuilds
it byte for byte.

## The checks

- `harness/smoke/run.sh` runs one case per harness script against a throwaway state and fake
  trees; it exits non-zero on any failure.
- `harness/test_restamp.py` is the restamp's own suite; run it from the core checkout, because
  its fixtures build with the shared package:

  ```sh
  (cd ../scry-core && PYTHONPATH=src uv run --no-sync python -m pytest \
      "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
  ```

## The records

- `reports/<block>/<lane>/<slice>/`: the writer, reader and corrector outputs of each slice,
  archived as they were written. They are a dated record and are not rewritten.
- `reports/map/`: which lane belongs to which block, with the evidence.
- `harness/mandates/`: the mandates the writers, readers and correctors ran under.
- `.claude/skills/kb-update/`: the procedure that turns a moved emulator pin into a plan.
