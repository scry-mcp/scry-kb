#!/bin/zsh
# The rows tool with the pinned sources; give it a subcommand and a dictionary path.
# It is the integrated tool of the knowledge branch (the one that closed and sealed the trees),
# not the older frozen copy the writers used before the base was integrated.
source ${0:A:h}/lib.sh
cd "$KB_CORE_TREE" && UV_NO_SYNC=1 exec uv run python -m scry_core.knowledge.rows \
  --mame "$KB_MAME_SRC" --dosbox "$KB_DOSBOX_SRC" \
  --rbil "$KB_RBIL_SRC" --datasheets "$KB_DOCUMENTS" "$@"
