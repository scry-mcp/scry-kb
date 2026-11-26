# scry-kb

Context for a coding assistant working on this repository. The public documentation starts at
`README.md`; this file says what the repository is, how to check a change, and where its rules
live.

## What this repository is

The private home of the method that produced the SCRY knowledge base: the harness, the mandates
that ran the lanes, the reports of how each slice was judged, and the material every row cites.
The base ships inside the SCRY MCP servers; this repository is how it was written and how it is
kept honest. It is private, publishes nothing, and makes no release.

## Checking a change

```sh
python3 fetch.py --verify
zsh harness/smoke/run.sh
# the restamp's cases build fixtures with the shared package, so they run from its worktree
(cd ../scry-core-knowledge && PYTHONPATH=src uv run --no-sync python -m pytest \
    "$OLDPWD/harness/test_restamp.py" -q -p no:reply_shapes -p no:cacheprovider)
```

`fetch.py --verify` hashes every file in `manifest.tsv` and `sources.tsv`; it is the check that
matters here, because a changed byte invalidates the citations resting on it. If you add a
document or change a stored file, update the manifest in the same commit.

## How work is done here

- English everywhere: code, comments, documents, commit messages.
- Conventional Commits; the body says why.
- Never regenerate a capture: every quote in a server's row is a digest of the capture's lines.
- A new test is seen failing first, by breaking the line it covers.
- No new check, hook or CI step is added without the maintainers asking for it.

## Rules

Path-scoped rules live in `.claude/rules/` and load when a file they govern is opened. They say
what the harness's three knobs are, how the smoke cases are run, and where the reports and the
material sit.
