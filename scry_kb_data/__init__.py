"""The SCRY knowledge base, published as one SQLite file and the manifest that describes it.

The file and the manifest are package data, so `DB` and `MANIFEST` name them wherever the
package is installed and a consumer opens the base without knowing which checkout built it.
`docs/schema.md` states what the file holds and what a consumer may rely on.
"""

from importlib.resources import files

#: The base's file name. It carries the version, which is what `pyproject.toml` reads.
DB_NAME = "scry-kb-1.0.0.sqlite"
__version__ = DB_NAME.removeprefix("scry-kb-").removesuffix(".sqlite")

_PACKAGE = "scry_kb_data"

#: The base itself, read by any SQLite client and by `scry_core.knowledge.Base.open`.
DB = files(_PACKAGE) / DB_NAME
#: What the base holds: counts, hashes, schema version and the commits it was built from.
MANIFEST = files(_PACKAGE) / "manifest.json"
