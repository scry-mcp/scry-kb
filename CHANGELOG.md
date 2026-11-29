# Changelog

## 1.0.0

- Publish the knowledge base as `scry-kb-data`: one SQLite file built by `scry-core`'s
  `knowledge.build` from the three trees, with the manifest that describes it.
- Add `docs/schema.md`, the tables and what a consumer may rely on, and `harness/build.sh`, the
  one command that builds the file and checks it against its manifest.
