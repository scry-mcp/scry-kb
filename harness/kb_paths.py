"""kb_paths.py: the harness's three knobs and the paths derived from them.

KB_SOURCES is the root of the pinned material: the corpora under sources/, the captures under
documents/. KB_TREES holds the three knowledge worktrees and the DOSBox-X checkout. The shell
harness resolves the same layout in lib.sh; a change to either changes both.
"""
import os
from pathlib import Path

def _dir(var, default):
    return Path(os.path.expanduser(os.environ.get(var) or default))

STATE = _dir("KB_STATE", "~/.local/state/scry/kb-groups")
SOURCES = _dir("KB_SOURCES", "~/.local/state/scry")
TREES = _dir("KB_TREES", "~/Code")

MAME_SRC = SOURCES / "sources" / "mame-mame0289"
RBIL_SRC = SOURCES / "sources" / "rbil61"
DOCUMENTS = SOURCES / "documents"

CORE_TREE = TREES / "scry-core-knowledge"
DX_TREE = TREES / "scry-dosbox-x-knowledge"
MAME_TREE = TREES / "scry-mame-knowledge"
DOSBOX_SRC = TREES / "dosbox-x-presence"

#: The package root each lane prefix writes into, with the parts its dictionaries declare.
TREES_BY_PREFIX = {
    "core": (CORE_TREE / "src" / "scry_core", ["doc", "dosbox-x", "mame"]),
    "dx": (DX_TREE / "src" / "scry_dosbox_x", ["doc", "dosbox-x"]),
    "mame": (MAME_TREE / "src" / "scry_mame", ["doc", "mame"]),
}
