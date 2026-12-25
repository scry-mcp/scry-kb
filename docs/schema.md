# The published base

`scry-kb-data` is the SCRY knowledge base as one SQLite file plus a JSON manifest that describes
it.

A consumer that wants the names the servers give to numbers, and the rows each name is checked
against, installs the package and opens the file `scry_kb_data.DB` names. This document says what
the file holds, what each column means, and what a consumer may rely on between releases.

## The package

| Name | Holds |
|---|---|
| `scry_kb_data.DB` | the base: `scry-kb-<version>.sqlite`, read with any SQLite client |
| `scry_kb_data.MANIFEST` | the manifest: counts, hashes, schema version and the commits it was built from |

A release is a version of the whole file, never a patch applied to an installed one. Its version
says what a consumer must expect:

| Change | Version |
|---|---|
| a correction inside an entry, with its key and its `served` state unchanged | patch |
| new entries, a new dictionary, a respelled key (so a new `id`), a re-seal that changes `served`, or an empty column filled | minor |
| any change to the tables or the meaning of a column | major |

The tables below are schema 1. `PRAGMA user_version` answers `1`, and the manifest says the same
under `schema`. A release that changes the schema comes with a new major version and an edit to
this document; a consumer checks `user_version` before reading anything else.

## The manifest

The manifest is written by the builder, then completed with what it cannot know: the package
version and the commits the three trees were at. Its keys:

| Key | Holds |
|---|---|
| `format` | `scry-kb-manifest/1`, the manifest's own shape |
| `schema` | the file's `PRAGMA user_version` |
| `integrity` | the answer to `PRAGMA integrity_check`, `"ok"` when the file is whole |
| `sha256`, `bytes` | the file's hash and size |
| `totals` | `entries`, `served` and `held`, over the whole file |
| `dictionaries` | one row per dictionary: `name`, `package`, `kind`, `scope`, `entries`, `served` |
| `pins` | each emulator's source pin, as the entries cite it |
| `sources` | the package names the file was built from |
| `release` | `kb_version`, `core` (`tag`, `commit`) and `servers`, keyed `scry-dosbox-x` and `scry-mame` |

The builder writes every key but `release`. Its `--check` compares the file against `schema`,
`integrity`, `totals`, `dictionaries`, `pins`, `bytes` and `sha256`; it does not compare `format`
or `sources`. The build is deterministic: the same three trees at the same commits give the same
bytes. The `sha256` therefore names the content, not the moment it was built.

## The tables

### `dictionary`: what each dictionary is

One row per dictionary in the file.

| Column | Meaning |
|---|---|
| `h` | the dictionary's number; `entry.h` points here |
| `name` | its name in the trees, unique |
| `title` | what it covers, as a person reads it |
| `kind` | the kind of entries it holds (see below) |
| `scope` | the machine, chip or subject the entries belong to |
| `covers` | the prose scope the tree records |
| `source` | `official` (the maker's or the vendor's documentation) or `emulator` |
| `package` | the tree it came from: `scry_core`, `scry_dosbox_x` or `scry_mame` |
| `parts` | a JSON array of the sealed parts the dictionary has: `doc`, `dosbox-x`, `mame` |
| `pins` | a JSON object, each emulator's pin as the entries cite it |

### `entry`: one name, with its numbers

| Column | Meaning |
|---|---|
| `n` | the entry's rowid; `entry_text` and `row` point here |
| `id` | `scope:kind:key`, with `:access` appended when the kind has directions; unique |
| `scope` | the machine, chip or subject, as in the dictionary |
| `kind` | `register`, `command`, `call`, `port`, `memory`, `vector`, `irq`, `error`, `input` or `device` |
| `key` | the key in its kind's one canonical spelling |
| `access` | `read`, `write`, or empty |
| `lo`, `hi` | the first and last number the key covers, inclusive; `NULL` when the key is not a number |
| `a_lo`, `a_hi` | the linear addresses a `memory` entry covers; `NULL` for every other kind |
| `name` | what the number is called |
| `device` | the DOSBox-X device behind a `port` entry, or empty (see below) |
| `h` | the dictionary, as `dictionary.h` |
| `aliases` | a JSON array of other names it is known by |
| `source` | `official` or `emulator` |
| `served` | `1` when the seal served the entry, `0` when it was held back |

`entry` holds every entry the trees contain. A server serves only the rows with `served = 1`;
the rest are also listed in `held`, so a consumer can tell what was withheld and where.

### `device`: which DOSBox-X device a port entry is

A `port` entry names the DOSBox-X device that emulates what it describes, so a consumer can set
aside the entries of a device the machine does not have. The value is one of these:

`motherboard`, `video`, `sblaster`, `adlib`, `gus`, `mpu401`, `gameport`, `serial`, `parallel`,
`disk`, `tandysound`.

It is empty where DOSBox-X emulates no such thing, though another device may still answer on those
ports, and on every entry of another kind. The entry's `scope` says its machine: `ibm-pc` or `tandy`.

### `row`: the lines an entry is checked against

One row per line of an entry's evidence, in the dictionary's order.

| Column | Meaning |
|---|---|
| `e` | the entry, as `entry.n` |
| `pos` | the row's position in the entry |
| `n` | the row's id inside its slice |
| `subject`, `party`, `vs`, `about`, `variant`, `state` | the row's fields, as the tree records them |
| `text` | the row's line, whole |
| `cites` | a JSON array of `[reference, lines]`, where `reference` is `datasheet:<name>`, `rbil61:<...>`, `dosbox-x:<file>` or `mame:<file>` |

### `verdict`: what an emulator does with a row

| Column | Meaning |
|---|---|
| `e` | the entry, as `entry.n` |
| `row` | the row's `n` |
| `emulator` | `dosbox-x` or `mame` |
| `class` | `agrees`, `differs`, `absent` or `unfollowed` |

### `alias`, `relation`, `device_port`

| Table | Columns | Holds |
|---|---|---|
| `alias` | `alias`, `n` | the entry's name and its aliases, casefolded |
| `relation` | `n`, `rel`, `target` | a typed link between entries |
| `device_port` | `n`, `lo`, `hi` | the ports a device answers on |

`relation` and `device_port` are part of the schema, so a file may carry no rows in them.

### `held`: the entries the seal withheld

| Column | Meaning |
|---|---|
| `id`, `scope`, `kind`, `key`, `lo`, `hi`, `device` | as the entry has them |
| `package` | the tree it came from |

### `document`: where a row's lines were read

| Column | Meaning |
|---|---|
| `package`, `name` | the document's name within its tree; a cite that starts `datasheet:` names it |
| `title`, `url`, `archive` | what it is and where it came from |
| `kind` | `maker-datasheet` or the tree's own kind |
| `text`, `tool`, `tool_version` | how it was captured and with what |
| `pdf`, `capture` | the SHA-256 of the source and of the stored capture |

### `entry_text`: the full-text index

A contentless FTS5 table with the columns `name`, `aliases` and `rows`, and `rowid` equal to
`entry.n`. `rows` is the text of the entry's `row` lines, joined. A search is
`SELECT ... FROM entry WHERE n IN (SELECT rowid FROM entry_text WHERE entry_text MATCH ?)`;
`scry_core.knowledge.Base` runs the same query over this file.

**The table is contentless** (`content=''`), so it stores the index and not the text:
`snippet()` and `highlight()` do not answer on it. A match can come from a name or an alias, and
has no row behind it; a fragment from a row comes from `row.text`, read by `entry.n` and
`row.pos`.

A client that searches needs SQLite built with FTS5. Without it the rest of the file still
reads; `Base.open` rebuilds a word index from `row.text` when the host has no FTS5, and so can a
consumer that needs one.

## What a consumer may rely on

- `PRAGMA user_version` is `1`, and the tables above exist with those columns and meanings.
- Every entry the base serves is in `entry` with `served = 1`; `held` lists the rest.
- `lo` and `hi` are inclusive, and they are the numbers the key stands for, not a spelling.
  `a_lo` and `a_hi` are the linear address range of a `memory` entry.
- `id` names one entry within a schema version. A release that respells a key changes its id.
- `row` rows are in the dictionary's order; `verdict.row` names one of them by its `n`.
- `dictionary.pins`, `dictionary.parts`, `entry.aliases`, `row.cites` are JSON text, so parse
  them rather than splitting on a separator.
- The file in a release is whole (`integrity` is `"ok"`) and matches `sha256` in the manifest.

## What a consumer may not rely on

- The order of `entry.n`: it follows the build, not a dictionary, so order queries explicitly.
- The number, order or names of the tables beyond schema 1.
- Anything the FTS table holds internally, including its shadow tables.
- Any manifest key not listed above; a later manifest may carry more.

## Versioning in practice

A release commits the built file, its manifest and the package together, under one tag. A
consumer pins that tag, so it never sees a file and a manifest from two releases.
`harness/build.sh` builds and checks them; the table above says what each kind of change earns.
