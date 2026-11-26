#!/bin/zsh
# lib.sh: the harness's three knobs and the paths derived from them. Source it, do not run it.
# KB_SOURCES is the root of the pinned material: the corpora under sources/, the captures under
# documents/. KB_TREES holds the three knowledge worktrees and the DOSBox-X checkout.
: "${KB_STATE:=$HOME/.local/state/scry/kb-groups}"
: "${KB_SOURCES:=$HOME/.local/state/scry}"
: "${KB_TREES:=$HOME/Code}"
export KB_STATE KB_SOURCES KB_TREES
KB_MAME_SRC=$KB_SOURCES/sources/mame-mame0289
KB_RBIL_SRC=$KB_SOURCES/sources/rbil61
KB_DOCUMENTS=$KB_SOURCES/documents
KB_CORE_TREE=$KB_TREES/scry-core-knowledge
KB_DX_TREE=$KB_TREES/scry-dosbox-x-knowledge
KB_MAME_TREE=$KB_TREES/scry-mame-knowledge
KB_DOSBOX_SRC=$KB_TREES/dosbox-x-presence
# The directory holding this file, whichever script sourced it.
KB_HARNESS=${${(%):-%x}:A:h}
