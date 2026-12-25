# Changelog

## 1.1.0

- Say which DOSBox-X device a port is: `device` is now filled on every `port` entry whose hardware
  DOSBox-X emulates. It was empty on every entry in 1.0.0; `docs/schema.md` lists its
  values.

## 1.0.0

- Publish the knowledge base as `scry-kb-data`: one SQLite file built by `scry-core`'s
  `knowledge.build` from the three trees, with the manifest that describes it.
- Add `docs/schema.md`, the tables and what a consumer may rely on, and `harness/build.sh`, the
  one command that builds the file and checks it against its manifest.
